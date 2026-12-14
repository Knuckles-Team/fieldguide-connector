"""The place each Fieldguide upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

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

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_gbif_species_http = client_factory(
    url_env="FIELDGUIDE_GBIF_BASE_URL",
    auth=NoAuth(),
    tls="gbif_species",
    delegation=True,
)

_gbif_occurrence_http = client_factory(
    url_env="FIELDGUIDE_GBIF_BASE_URL",
    auth=NoAuth(),
    tls="gbif_occurrence",
    delegation=True,
)

_inaturalist_http = client_factory(
    url_env="FIELDGUIDE_INAT_BASE_URL",
    auth=NoAuth(),
    tls="inaturalist",
    delegation=True,
)

_uniprot_http = client_factory(
    url_env="FIELDGUIDE_UNIPROT_BASE_URL",
    auth=NoAuth(),
    tls="uniprot",
    delegation=True,
)

_ncbi_http = client_factory(
    url_env="FIELDGUIDE_NCBI_BASE_URL",
    auth=NoAuth(),
    tls="ncbi",
    delegation=True,
)

_rcsb_data_http = client_factory(
    url_env="FIELDGUIDE_RCSB_DATA_BASE_URL",
    auth=NoAuth(),
    tls="rcsb_data",
    delegation=True,
)

_rcsb_search_http = client_factory(
    url_env="FIELDGUIDE_RCSB_SEARCH_BASE_URL",
    auth=NoAuth(),
    tls="rcsb_search",
    delegation=True,
)

_gbif_protected_http = client_factory(
    url_env="FIELDGUIDE_GBIF_BASE_URL",
    auth=NoAuth(),
    tls="gbif_protected",
    delegation=True,
)


def get_gbif_species_client() -> GbifSpeciesApi:
    """Return the gbif_species client over the SDK-governed HTTP client."""
    return GbifSpeciesApi(_gbif_species_http())


def get_gbif_occurrence_client() -> GbifOccurrenceApi:
    """Return the gbif_occurrence client over the SDK-governed HTTP client."""
    return GbifOccurrenceApi(_gbif_occurrence_http())


def get_inaturalist_client() -> InaturalistApi:
    """Return the inaturalist client over the SDK-governed HTTP client."""
    return InaturalistApi(_inaturalist_http())


def get_uniprot_client() -> UniprotApi:
    """Return the uniprot client over the SDK-governed HTTP client."""
    return UniprotApi(_uniprot_http())


def get_ncbi_client() -> NcbiApi:
    """Return the ncbi client over the SDK-governed HTTP client."""
    return NcbiApi(_ncbi_http())


def get_rcsb_data_client() -> RcsbDataApi:
    """Return the rcsb_data client over the SDK-governed HTTP client."""
    return RcsbDataApi(_rcsb_data_http())


def get_rcsb_search_client() -> RcsbSearchApi:
    """Return the rcsb_search client over the SDK-governed HTTP client."""
    return RcsbSearchApi(_rcsb_search_http())


def get_gbif_protected_client() -> GbifProtectedApi:
    """Return the gbif_protected client over the SDK-governed HTTP client."""
    return GbifProtectedApi(_gbif_protected_http())
