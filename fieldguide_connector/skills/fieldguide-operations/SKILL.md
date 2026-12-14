---
name: fieldguide-operations
skill_type: skill
domain: connector
description: Operate Fieldguide through its MCP tools. Use when reading or changing Fieldguide records.
---

# Fieldguide operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Gbif Species
- `gbif_species_species_search`: read. Search the GBIF backbone by name or query.
- `gbif_species_species_by_key`: read. Fetch one GBIF backbone species by usage key.
- `gbif_species_species_match`: read. Match a scientific name against the GBIF backbone.

## Gbif Occurrence
- `gbif_occurrence_occurrence_search`: read. Search GBIF occurrence records.

## Inaturalist
- `inaturalist_observations_search`: read. Search iNaturalist observations.
- `inaturalist_observation_by_id`: read. Fetch one observation by id.
- `inaturalist_observation_species_counts`: read. Species counts under observation filters.
- `inaturalist_taxon_search`: read. Search iNaturalist taxa.
- `inaturalist_taxon_by_id`: read. Fetch one taxon by id.
- `inaturalist_controlled_terms`: read. List iNaturalist controlled terms.
- `inaturalist_terms_for_taxon`: read. Controlled terms for one taxon.
- `inaturalist_places_nearby`: read. Nearby iNaturalist places.
- `inaturalist_place_by_id`: read. iNaturalist place details.
- `inaturalist_project_search`: read. Search iNaturalist projects.
- `inaturalist_project_by_id`: read. iNaturalist project details.

## Uniprot
- `uniprot_uniprotkb_search`: read. Search UniProtKB.
- `uniprot_uniprotkb_by_accession`: read. Fetch one UniProtKB entry.
- `uniprot_uniprotkb_stream`: read. Stream entries matching a query.

## Ncbi
- `ncbi_esearch`: read. Search an NCBI database.
- `ncbi_esummary`: read. Summaries for NCBI unique identifiers.
- `ncbi_efetch`: read. Fetch records from an NCBI database.
- `ncbi_elink`: read. Link records between two NCBI databases.

## Rcsb Data
- `rcsb_data_entry_by_id`: read. Structure entry metadata by PDB id.
- `rcsb_data_polymer_entity`: read. Polymer entity description.
- `rcsb_data_assembly`: read. Structural assembly description.
- `rcsb_data_chemcomp`: read. Chemical component (ligand) description.

## Rcsb Search
- `rcsb_search_search_query`: read. Structure search; pass the raw RCSB query object as the json query parameter. Verified live in GET form, which avoids the body-wrapping gap a POST body would hi.

## Gbif Protected
- `gbif_protected_species_threat_status`: read. Red List threat category of one GBIF backbone species.
- `gbif_protected_species_range`: read. Occurrence records of one taxon inside a WKT geometry (the occurrence range).
- `gbif_protected_species_survey_window`: read. Occurrence facets of one taxon; facet=month with limit=0 returns the month histogram (the survey window).
