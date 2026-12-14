# Data model: fieldguide-connector

Each record class below is declared in `fieldguide_connector/ontology/fieldguide.ttl` under the core class named in the Parent column. The Source column names the client prefix in `fieldguide_connector/connector_sources.py` that serves it. A record keeps the upstream fields it was read with; the connector adds no field of its own.

| Class | Parent | Source | Identity and key fields |
|-------|--------|--------|-------------------------|
| `GbifSpecies` | `core:Taxon` | `gbif_species` | usage key, scientific name, rank |
| `GbifOccurrence` | `core:Observation` | `gbif_occurrence` | occurrence key, taxon key, position, event date |
| `InaturalistObservation` | `core:Observation` | `inaturalist` | observation identifier, taxon, position, quality grade |
| `UniprotEntry` | `core:ScientificEntity` | `uniprot` | accession, protein name, source taxon |
| `NcbiRecord` | `core:ScientificEntity` | `ncbi` | database, unique identifier, summary |
| `RcsbEntry` | `core:ScientificEntity` | `rcsb_data` | structure entry identifier, title |
| `RcsbSearchResult` | `core:SearchResult` | `rcsb_search` | query, ranked hit identifiers |
| `ProtectedSpeciesRange` | `core:Observation` | `gbif_protected` | taxon key, threat category, occurrence range, month histogram |

The survey window of a species is the set of months with a non-zero count in the month histogram.
