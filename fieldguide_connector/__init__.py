"""MCP connector for Fieldguide."""

from scion_sdk.connector import Connector

from .api_client import (
    GbifOccurrenceApi,
    GbifProtectedApi,
    GbifSpeciesApi,
    InaturalistApi,
    NcbiApi,
    RcsbDataApi,
    RcsbSearchApi,
    UniprotApi,
)
from .auth import (
    get_gbif_occurrence_client,
    get_gbif_protected_client,
    get_gbif_species_client,
    get_inaturalist_client,
    get_ncbi_client,
    get_rcsb_data_client,
    get_rcsb_search_client,
    get_uniprot_client,
)

connector = Connector(
    api=GbifSpeciesApi,
    get_client=get_gbif_species_client,
    tool_prefix="gbif_species",
    verbose_targets=(
        {
            "client_cls": GbifOccurrenceApi,
            "get_client": get_gbif_occurrence_client,
            "prefix": "gbif_occurrence",
        },
        {
            "client_cls": InaturalistApi,
            "get_client": get_inaturalist_client,
            "prefix": "inaturalist",
        },
        {
            "client_cls": UniprotApi,
            "get_client": get_uniprot_client,
            "prefix": "uniprot",
        },
        {"client_cls": NcbiApi, "get_client": get_ncbi_client, "prefix": "ncbi"},
        {
            "client_cls": RcsbDataApi,
            "get_client": get_rcsb_data_client,
            "prefix": "rcsb_data",
        },
        {
            "client_cls": RcsbSearchApi,
            "get_client": get_rcsb_search_client,
            "prefix": "rcsb_search",
        },
        {
            "client_cls": GbifProtectedApi,
            "get_client": get_gbif_protected_client,
            "prefix": "gbif_protected",
        },
    ),
    instructions="Operate Fieldguide. Read before you change; confirm before you delete.",
)
