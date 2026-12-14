"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="gbif_species_species_search",
        source_id="gbif_species_gbif_species",
        record_type="GbifSpecies",
        id_field="id",
        ontology_class="GbifSpecies",
        fields={"id": "id"},
    ),
    source_meta(
        tool="gbif_occurrence_occurrence_search",
        source_id="gbif_occurrence_gbif_occurrence",
        record_type="GbifOccurrence",
        id_field="id",
        ontology_class="GbifOccurrence",
        fields={"id": "id"},
    ),
    source_meta(
        tool="inaturalist_observations_search",
        source_id="inaturalist_inaturalist_observation",
        record_type="InaturalistObservation",
        id_field="id",
        ontology_class="InaturalistObservation",
        fields={"id": "id"},
    ),
    source_meta(
        tool="uniprot_uniprotkb_search",
        source_id="uniprot_uniprot_entry",
        record_type="UniprotEntry",
        id_field="id",
        ontology_class="UniprotEntry",
        fields={"id": "id"},
    ),
    source_meta(
        tool="ncbi_esearch",
        source_id="ncbi_ncbi_record",
        record_type="NcbiRecord",
        id_field="id",
        ontology_class="NcbiRecord",
        fields={"id": "id"},
    ),
    source_meta(
        tool="rcsb_data_entry_by_id",
        source_id="rcsb_data_rcsb_entry",
        record_type="RcsbEntry",
        id_field="id",
        ontology_class="RcsbEntry",
        fields={"id": "id"},
    ),
    source_meta(
        tool="rcsb_search_search_query",
        source_id="rcsb_search_rcsb_search_result",
        record_type="RcsbSearchResult",
        id_field="id",
        ontology_class="RcsbSearchResult",
        fields={"id": "id"},
    ),
    source_meta(
        tool="gbif_protected_species_threat_status",
        source_id="gbif_protected_protected_species_range",
        record_type="ProtectedSpeciesRange",
        id_field="id",
        ontology_class="ProtectedSpeciesRange",
        fields={"id": "id"},
    ),
)
