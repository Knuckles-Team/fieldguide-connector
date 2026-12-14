# CONN-FIELDGUIDE-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-FIELDGUIDE-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `fieldguide_connector/ontology/fieldguide.ttl`.

## Record classes

- `GbifSpecies` (Gbif Species) rolls up onto `core:Taxon`, `core:Concept`.
  - Source `gbif_species_gbif_species` read by `gbif_species_species_search`; the id is `id`; fields: `id` from `id`.
- `GbifOccurrence` (Gbif Occurrence) rolls up onto `core:Observation`, `core:Concept`.
  - Source `gbif_occurrence_gbif_occurrence` read by `gbif_occurrence_occurrence_search`; the id is `id`; fields: `id` from `id`.
- `InaturalistObservation` (Inaturalist Observation) rolls up onto `core:Observation`, `core:Concept`.
  - Source `inaturalist_inaturalist_observation` read by `inaturalist_observations_search`; the id is `id`; fields: `id` from `id`.
- `UniprotEntry` (Uniprot Entry) rolls up onto `core:ScientificEntity`, `core:Concept`.
  - Source `uniprot_uniprot_entry` read by `uniprot_uniprotkb_search`; the id is `id`; fields: `id` from `id`.
- `NcbiRecord` (Ncbi Record) rolls up onto `core:ScientificEntity`, `core:Concept`.
  - Source `ncbi_ncbi_record` read by `ncbi_esearch`; the id is `id`; fields: `id` from `id`.
- `RcsbEntry` (Rcsb Entry) rolls up onto `core:ScientificEntity`, `core:Concept`.
  - Source `rcsb_data_rcsb_entry` read by `rcsb_data_entry_by_id`; the id is `id`; fields: `id` from `id`.
- `RcsbSearchResult` (Rcsb Search Result) rolls up onto `core:SearchResult`, `core:Concept`.
  - Source `rcsb_search_rcsb_search_result` read by `rcsb_search_search_query`; the id is `id`; fields: `id` from `id`.
- `ProtectedSpeciesRange` (Protected Species Range) rolls up onto `core:Observation`, `core:Concept`.
  - Source `gbif_protected_protected_species_range` read by `gbif_protected_species_threat_status`; the id is `id`; fields: `id` from `id`.

## Ontology

Join properties the ontology declares:

- `observedInRegion` joins `GbifOccurrence` onto the core class `Region`.
- `observedAtPlace` joins `InaturalistObservation` onto the core class `Place`.
- `taxonRangeRegion` joins `GbifSpecies` onto the core class `Region`.
- `taxonOrigin` joins `UniprotEntry` onto the core class `Taxon`.
- `referencesTaxon` joins `NcbiRecord` onto the core class `Taxon`.
- `describesChemicalEntity` joins `RcsbEntry` onto the core class `ChemicalEntityTerm`.
- `searchHits` joins `RcsbSearchResult` onto the core class `SearchResult`.
- `protectedRangeRegion` joins `GbifSpecies` onto the core class `Region`.
- `speciesRangeRegion` joins `ProtectedSpeciesRange` onto the core class `Region`.

## Identity and key fields

A record keeps the upstream fields it was read with; the connector adds no field of its own.

| Class | Identity and key fields |
|-------|-------------------------|
| `GbifSpecies` | usage key, scientific name, rank |
| `GbifOccurrence` | occurrence key, taxon key, position, event date |
| `InaturalistObservation` | observation identifier, taxon, position, quality grade |
| `UniprotEntry` | accession, protein name, source taxon |
| `NcbiRecord` | database, unique identifier, summary |
| `RcsbEntry` | structure entry identifier, title |
| `RcsbSearchResult` | query, ranked hit identifiers |
| `ProtectedSpeciesRange` | taxon key, threat category, occurrence range, month histogram |

The survey window of a species is the set of months with a non-zero count in the month histogram.
