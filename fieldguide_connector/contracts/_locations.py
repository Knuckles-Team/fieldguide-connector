"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "gbif_species_gbif_species",
        ("GbifSpecies",),
        "FIELDGUIDE_GBIF_BASE_URL",
        "gbif_species_species_search",
        federation_key="id",
    ),
    DataLocation(
        "gbif_occurrence_gbif_occurrence",
        ("GbifOccurrence",),
        "FIELDGUIDE_GBIF_BASE_URL",
        "gbif_occurrence_occurrence_search",
        federation_key="id",
    ),
    DataLocation(
        "inaturalist_inaturalist_observation",
        ("InaturalistObservation",),
        "FIELDGUIDE_INAT_BASE_URL",
        "inaturalist_observations_search",
        federation_key="id",
    ),
    DataLocation(
        "uniprot_uniprot_entry",
        ("UniprotEntry",),
        "FIELDGUIDE_UNIPROT_BASE_URL",
        "uniprot_uniprotkb_search",
        federation_key="id",
    ),
    DataLocation(
        "ncbi_ncbi_record",
        ("NcbiRecord",),
        "FIELDGUIDE_NCBI_BASE_URL",
        "ncbi_esearch",
        federation_key="id",
    ),
    DataLocation(
        "rcsb_data_rcsb_entry",
        ("RcsbEntry",),
        "FIELDGUIDE_RCSB_DATA_BASE_URL",
        "rcsb_data_entry_by_id",
        federation_key="id",
    ),
    DataLocation(
        "rcsb_search_rcsb_search_result",
        ("RcsbSearchResult",),
        "FIELDGUIDE_RCSB_SEARCH_BASE_URL",
        "rcsb_search_search_query",
        federation_key="id",
    ),
)
