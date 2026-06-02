# Musiconis Lexicon: Roadmap to a Knowledge Graph

## Current Status: Prototype Phase Complete ✅
*   **Data Integrity:** Deep cleaning and analysis of the 1,468-entry CSV performed.
*   **Semantic Prototyping:** Successful modeling of polysemous terms (e.g., *actor*) using OntoLex-Lemon.
*   **Interactive Visualization:** React + D3.js prototype delivered, featuring faceted search and semantic network views.
*   **LOD Readiness:** SPARQL query templates and RDF samples prepared.

## Phase 1: Data Structuring & LOD Enrichment (Months 1-3)
*   **Full RDF Transformation:** Convert the entire CSV dataset into RDF using the **OntoLex-Lemon** model.
    *   Map terms to `LexicalEntry` and `Form`.
    *   Consolidate polysemous terms (e.g., *actor*) into single entries with multiple `LexicalSense` nodes.
*   **Thematic Taxonomy (SKOS):** Build a hierarchy of musical concepts (Instruments, Actions, Performers) using SKOS.
*   **External Alignment:** Link entries to external authorities:
    *   Instruments -> [MIMO](http://www.mimo-db.eu/contexts/mimo) / [Wikidata](https://www.wikidata.org/).
    *   Concepts -> [Getty AAT](https://www.getty.edu/research/tools/vocabularies/aat/) / [Iconclass](https://iconclass.org/).
    *   Geography/Places -> [Pleiades](https://pleiades.stoa.org/).

## Phase 2: Backend & Infrastructure (Months 4-5)
*   **Triple Store Deployment:** Host a SPARQL endpoint (e.g., Apache Jena Fuseki) on Huma-Num infrastructure.
*   **Persistent Identifiers:** Implement a URI policy (`musiconis.huma-num.fr/lexique/id/...`) with content negotiation (HTML/RDF).
*   **Data Validation:** Implement SHACL shapes to ensure graph consistency.

## Phase 3: Interactive Exploration (Months 6-9)
*   **Faceted Explorer:** A high-performance search interface filtering by language (Latin/Oïl/Occitan), category, and historical stratum.
*   **Semantic Network View:** Interactive graph visualization showing the links between terms, concepts, and languages.
*   **Iconographic Bridge:** Integration with the main Musiconis database to display iconographic "witnesses" for each term.
*   **Diachronic Trace:** A visual timeline showing the evolution of terms from Classical Latin to vernacular languages.

## Phase 4: Open Science & Sustainability (Months 10-12)
*   **SPARQL Playground:** A web-based query editor for researchers.
*   **API & Exports:** Provide bulk downloads in Turtle, JSON-LD, and CSV.
*   **Long-term Archiving:** Deposit periodic snapshots to Zenodo and CINES.

---
*Created on: June 1, 2026*
