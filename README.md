# fieldguide-connector

![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/fieldguide-connector)

> MCP connector for Fieldguide.

## Overview

The connector serves the Fieldguide API over MCP, one tool per operation, one prefix per upstream. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `gbif_species_species_search` | Search the GBIF backbone by name or query |
| `gbif_species_species_by_key` | Fetch one GBIF backbone species by usage key |
| `gbif_species_species_match` | Match a scientific name against the GBIF backbone |
| `gbif_occurrence_occurrence_search` | Search GBIF occurrence records |
| `inaturalist_observations_search` | Search iNaturalist observations |
| `inaturalist_observation_by_id` | Fetch one observation by id |
| `inaturalist_observation_species_counts` | Species counts under observation filters |
| `inaturalist_taxon_search` | Search iNaturalist taxa |
| `inaturalist_taxon_by_id` | Fetch one taxon by id |
| `inaturalist_controlled_terms` | List iNaturalist controlled terms |
| `inaturalist_terms_for_taxon` | Controlled terms for one taxon |
| `inaturalist_places_nearby` | Nearby iNaturalist places |
| `inaturalist_place_by_id` | iNaturalist place details |
| `inaturalist_project_search` | Search iNaturalist projects |
| `inaturalist_project_by_id` | iNaturalist project details |
| `uniprot_uniprotkb_search` | Search UniProtKB |
| `uniprot_uniprotkb_by_accession` | Fetch one UniProtKB entry |
| `uniprot_uniprotkb_stream` | Stream entries matching a query |
| `ncbi_esearch` | Search an NCBI database |
| `ncbi_esummary` | Summaries for NCBI unique identifiers |
| `ncbi_efetch` | Fetch records from an NCBI database |
| `ncbi_elink` | Link records between two NCBI databases |
| `rcsb_data_entry_by_id` | Structure entry metadata by PDB id |
| `rcsb_data_polymer_entity` | Polymer entity description |
| `rcsb_data_assembly` | Structural assembly description |
| `rcsb_data_chemcomp` | Chemical component (ligand) description |
| `rcsb_search_search_query` | Structure search; pass the raw RCSB query object as the json query parameter. Verified live in GET form, which avoids the body-wrapping gap a POST body would hi |
| `gbif_protected_species_threat_status` | Red List threat category of one GBIF backbone species |
| `gbif_protected_species_range` | Occurrence records of one taxon inside a WKT geometry (the occurrence range) |
| `gbif_protected_species_survey_window` | Occurrence facets of one taxon; facet=month with limit=0 returns the month histogram (the survey window) |

## Data sources

Declared in `fieldguide_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `gbif_species_gbif_species` | `gbif_species_species_search` | `GbifSpecies` |
| `gbif_occurrence_gbif_occurrence` | `gbif_occurrence_occurrence_search` | `GbifOccurrence` |
| `inaturalist_inaturalist_observation` | `inaturalist_observations_search` | `InaturalistObservation` |
| `uniprot_uniprot_entry` | `uniprot_uniprotkb_search` | `UniprotEntry` |
| `ncbi_ncbi_record` | `ncbi_esearch` | `NcbiRecord` |
| `rcsb_data_rcsb_entry` | `rcsb_data_entry_by_id` | `RcsbEntry` |
| `rcsb_search_rcsb_search_result` | `rcsb_search_search_query` | `RcsbSearchResult` |
| `gbif_protected_protected_species_range` | `gbif_protected_species_threat_status` | `ProtectedSpeciesRange` |

## Installation

The connector is not on a package index yet, so install it from the repository.

```bash
pip install "fieldguide-connector @ git+https://github.com/Knuckles-Team/fieldguide-connector"
fieldguide-connector --transport stdio
```

For HTTP, `fieldguide-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `FIELDGUIDE_GBIF_BASE_URL` | Endpoint | The gbif_species API base URL. |
| `FIELDGUIDE_GBIF_BASE_URL` | Endpoint | The gbif_occurrence API base URL. |
| `FIELDGUIDE_INAT_BASE_URL` | Endpoint | The inaturalist API base URL. |
| `FIELDGUIDE_UNIPROT_BASE_URL` | Endpoint | The uniprot API base URL. |
| `FIELDGUIDE_NCBI_BASE_URL` | Endpoint | The ncbi API base URL. |
| `FIELDGUIDE_RCSB_DATA_BASE_URL` | Endpoint | The rcsb_data API base URL. |
| `FIELDGUIDE_RCSB_SEARCH_BASE_URL` | Endpoint | The rcsb_search API base URL. |
| `FIELDGUIDE_GBIF_BASE_URL` | Endpoint | The gbif_protected API base URL. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/fieldguide-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/fieldguide-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
