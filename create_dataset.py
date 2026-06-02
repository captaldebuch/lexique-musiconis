
import json
import csv
import re

def parse_raw_lexicon(file_path):
    lexicon_data = []
    current_entry = None
    
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Regex for standard lines: term, [inflections], [pos] (language) : definition
    # Pattern explanation:
    # 1. ^([^,:(]+) -> Term (everything before first comma, colon or paren)
    # 2. (?:,\s*([^:(]+))? -> Optional middle part (inflections/pos)
    # 3. \s*\(([^)]+)\) -> Language in parentheses
    # 4. \s*:\s*(.*)$ -> Definition after colon
    pattern = re.compile(r'^([^,:(]+)(?:,\s*([^:(]+))?\s*\(([^)]+)\)\s*:\s*(.*)$')

    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
            
        match = pattern.match(line)
        if match:
            term = match.group(1).strip()
            # If group 2 contains part of speech like 'n. m.' or 'verbe'
            pos_part = match.group(2).strip() if match.group(2) else ""
            lang = match.group(3).strip()
            definition = match.group(4).strip()
            
            category = "General"
            if "verbe" in pos_part.lower():
                category = "Action"
            elif "n. " in pos_part.lower():
                category = "Noun"
            
            # Simple heuristic for refined categories
            def_lower = definition.lower()
            if any(w in def_lower for w in ["instrument", "flute", "trompette", "viele", "harpe", "orgue", "cloche", "cor", "busine", "chaleme", "psalterion", "rote", "luth", "guiterne", "cymbal"]):
                category = "Instrument"
            elif any(w in def_lower for w in ["danse", "bal", "ronde", "tresque", "branle"]):
                category = "Dance"
            elif any(w in def_lower for w in ["chanteur", "jongleur", "menestrel", "acteur", "performer", "heraut", "chantre", "musicien"]):
                category = "Performer"
            elif any(w in def_lower for w in ["chant", "psalmodie", "chanson", "poeme", "recit", "conte", "hymne"]):
                category = "Musical/Literary Work"
            elif any(w in def_lower for w in ["partie d'orgue", "partie de", "battant", "anse", "corde", "tuyau", "soufflet", "anche", "cheville", "archet", "plectre"]):
                category = "Part"
            elif any(w in def_lower for w in ["son", "bruit", "vacarme", "cri", "clameur", "écho", "harmonie", "consonnance", "dissonance"]):
                category = "Sound"

            current_entry = {
                'Term': term,
                'Language': lang,
                'Category': category,
                'Definition': definition,
                'Context': pos_part,
                'Source': 'Lexique Musiconis'
            }
            lexicon_data.append(current_entry)
            
            # Look ahead for extra blocks like the chantonnet example
            j = i + 1
            while j < len(lines):
                next_line = lines[j].strip()
                if not next_line:
                    j += 1
                    continue
                # If we see labels, append to current entry
                if any(next_line.startswith(lbl) for label in ["Variable", "Dates", "Source Primaire", "Source Secondaire"] for lbl in [label]):
                    current_entry['Context'] += f" | {next_line}"
                    j += 1
                elif ":" not in next_line and "(" not in next_line and len(next_line) > 5:
                    # Likely an example quote
                    current_entry['Definition'] += f" (Ex: {next_line})"
                    j += 1
                else:
                    break
            i = j - 1
        i += 1
        
    return lexicon_data

def extract_lexicon_from_db(json_file):
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        docs = data.get('doc', [])
    except:
        return []
    
    lexicon_data = []
    seen_terms = set()

    for doc in docs:
        # Extract instruments
        inst_list = doc.get('instrument_fr', [])
        if isinstance(inst_list, str): inst_list = [inst_list]
        for inst in inst_list:
            if inst and inst not in seen_terms:
                lexicon_data.append({
                    'Term': inst, 'Language': 'French', 'Category': 'Instrument',
                    'Definition': f"Instrument identifié dans Musiconis: {inst}",
                    'Context': doc.get('titremusiconis_fr', ''), 'Source': 'Musiconis Database'
                })
                seen_terms.add(inst)
        
        # Extract performers
        perf_list = doc.get('performateur_type_fr', [])
        if isinstance(perf_list, str): perf_list = [perf_list]
        for perf in perf_list:
            if perf and perf not in seen_terms:
                lexicon_data.append({
                    'Term': perf, 'Language': 'French', 'Category': 'Performer',
                    'Definition': f"Type de performateur identifié dans Musiconis: {perf}",
                    'Context': doc.get('titremusiconis_fr', ''), 'Source': 'Musiconis Database'
                })
                seen_terms.add(perf)

    return lexicon_data

# Run parsing
raw_data = parse_raw_lexicon('3-MUSICONIS-LAB/lexiqueMusiconis/raw_lexicon.txt')
db_data = extract_lexicon_from_db('3-MUSICONIS-LAB/MusiconisBook/musiconis_solr_data_2025.json')

# Merge and dedup
final_lexicon = []
seen = set()
for entry in raw_data + db_data:
    key = (entry['Term'].lower(), entry['Language'].lower())
    if key not in seen:
        final_lexicon.append(entry)
        seen.add(key)

# Write to CSV
with open('3-MUSICONIS-LAB/lexiqueMusiconis/musiconis_lexicon_dataset.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['Term', 'Language', 'Category', 'Definition', 'Context', 'Source'])
    writer.writeheader()
    for entry in final_lexicon:
        writer.writerow(entry)

print(f"Dataset created with {len(final_lexicon)} unique terms.")
