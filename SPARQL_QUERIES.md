# Musiconis Lexicon: SPARQL Query Examples

These queries are designed to run against the future Musiconis SPARQL endpoint once the RDF transformation is complete.

## 1. List all polysemous terms
Find terms that have more than one sense (e.g., terms with different meanings across Latin strata).

```sparql
PREFIX ontolex: <http://www.w3.org/ns/lemon/ontolex#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?term (COUNT(?sense) AS ?senseCount)
WHERE {
  ?entry a ontolex:LexicalEntry ;
         ontolex:canonicalForm [ ontolex:writtenRep ?term ] ;
         ontolex:sense ?sense .
}
GROUP BY ?term
HAVING (COUNT(?sense) > 1)
ORDER BY DESC(?senseCount)
```

## 2. Diachronic Evolution of a Concept
Find all terms in all languages that refer to the same abstract concept (e.g., "Chordophone").

```sparql
PREFIX ontolex: <http://www.w3.org/ns/lemon/ontolex#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX dct: <http://purl.org/dc/terms/>

SELECT ?term ?language ?stratum
WHERE {
  ?entry ontolex:canonicalForm [ ontolex:writtenRep ?term ] ;
         dct:language ?language ;
         ontolex:sense ?sense .
  ?sense ontolex:reference <http://musiconis.huma-num.fr/lexique/id/concept_chordophone> .
  OPTIONAL { ?sense dct:temporal ?stratum }
}
ORDER BY ?language ?stratum
```

## 3. Find terms aligned with Wikidata
Retrieve the Wikidata link for all instruments in the lexicon.

```sparql
PREFIX ontolex: <http://www.w3.org/ns/lemon/ontolex#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?term ?wikidataURI
WHERE {
  ?entry ontolex:canonicalForm [ ontolex:writtenRep ?term ] ;
         ontolex:sense ?sense .
  ?sense rdfs:seeAlso ?wikidataURI .
  FILTER(CONTAINS(STR(?wikidataURI), "wikidata.org"))
}
```

## 4. Count entries by language
A statistical overview of the lexicon's composition.

```sparql
PREFIX ontolex: <http://www.w3.org/ns/lemon/ontolex#>
PREFIX dct: <http://purl.org/dc/terms/>

SELECT ?language (COUNT(?entry) AS ?count)
WHERE {
  ?entry a ontolex:LexicalEntry ;
         dct:language ?language .
}
GROUP BY ?language
ORDER BY DESC(?count)
```
