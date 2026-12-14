"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .gbif_occurrence_occurrence import (
    GBIF_OCCURRENCE_OCCURRENCE_CONTRACTS,
    GBIF_OCCURRENCE_OCCURRENCE_LINKS,
)
from .gbif_protected_occurrence import (
    GBIF_PROTECTED_OCCURRENCE_CONTRACTS,
    GBIF_PROTECTED_OCCURRENCE_LINKS,
)
from .gbif_protected_species import (
    GBIF_PROTECTED_SPECIES_CONTRACTS,
    GBIF_PROTECTED_SPECIES_LINKS,
)
from .gbif_species_species import (
    GBIF_SPECIES_SPECIES_CONTRACTS,
    GBIF_SPECIES_SPECIES_LINKS,
)
from .inaturalist_controlled_terms import (
    INATURALIST_CONTROLLED_TERMS_CONTRACTS,
    INATURALIST_CONTROLLED_TERMS_LINKS,
)
from .inaturalist_observations import (
    INATURALIST_OBSERVATIONS_CONTRACTS,
    INATURALIST_OBSERVATIONS_LINKS,
)
from .inaturalist_places import INATURALIST_PLACES_CONTRACTS, INATURALIST_PLACES_LINKS
from .inaturalist_projects import (
    INATURALIST_PROJECTS_CONTRACTS,
    INATURALIST_PROJECTS_LINKS,
)
from .inaturalist_taxa import INATURALIST_TAXA_CONTRACTS, INATURALIST_TAXA_LINKS
from .ncbi_efetch_fcgi import NCBI_EFETCH_FCGI_CONTRACTS, NCBI_EFETCH_FCGI_LINKS
from .ncbi_elink_fcgi import NCBI_ELINK_FCGI_CONTRACTS, NCBI_ELINK_FCGI_LINKS
from .ncbi_esearch_fcgi import NCBI_ESEARCH_FCGI_CONTRACTS, NCBI_ESEARCH_FCGI_LINKS
from .ncbi_esummary_fcgi import NCBI_ESUMMARY_FCGI_CONTRACTS, NCBI_ESUMMARY_FCGI_LINKS
from .rcsb_data_rest import RCSB_DATA_REST_CONTRACTS, RCSB_DATA_REST_LINKS
from .rcsb_search_rcsbsearch import (
    RCSB_SEARCH_RCSBSEARCH_CONTRACTS,
    RCSB_SEARCH_RCSBSEARCH_LINKS,
)
from .uniprot_uniprotkb import UNIPROT_UNIPROTKB_CONTRACTS, UNIPROT_UNIPROTKB_LINKS

CONTRACTS = (
    *GBIF_SPECIES_SPECIES_CONTRACTS,
    *GBIF_OCCURRENCE_OCCURRENCE_CONTRACTS,
    *INATURALIST_OBSERVATIONS_CONTRACTS,
    *INATURALIST_TAXA_CONTRACTS,
    *INATURALIST_CONTROLLED_TERMS_CONTRACTS,
    *INATURALIST_PLACES_CONTRACTS,
    *INATURALIST_PROJECTS_CONTRACTS,
    *UNIPROT_UNIPROTKB_CONTRACTS,
    *NCBI_ESEARCH_FCGI_CONTRACTS,
    *NCBI_ESUMMARY_FCGI_CONTRACTS,
    *NCBI_EFETCH_FCGI_CONTRACTS,
    *NCBI_ELINK_FCGI_CONTRACTS,
    *RCSB_DATA_REST_CONTRACTS,
    *RCSB_SEARCH_RCSBSEARCH_CONTRACTS,
    *GBIF_PROTECTED_SPECIES_CONTRACTS,
    *GBIF_PROTECTED_OCCURRENCE_CONTRACTS,
)
LINKS = (
    *GBIF_SPECIES_SPECIES_LINKS,
    *GBIF_OCCURRENCE_OCCURRENCE_LINKS,
    *INATURALIST_OBSERVATIONS_LINKS,
    *INATURALIST_TAXA_LINKS,
    *INATURALIST_CONTROLLED_TERMS_LINKS,
    *INATURALIST_PLACES_LINKS,
    *INATURALIST_PROJECTS_LINKS,
    *UNIPROT_UNIPROTKB_LINKS,
    *NCBI_ESEARCH_FCGI_LINKS,
    *NCBI_ESUMMARY_FCGI_LINKS,
    *NCBI_EFETCH_FCGI_LINKS,
    *NCBI_ELINK_FCGI_LINKS,
    *RCSB_DATA_REST_LINKS,
    *RCSB_SEARCH_RCSBSEARCH_LINKS,
    *GBIF_PROTECTED_SPECIES_LINKS,
    *GBIF_PROTECTED_OCCURRENCE_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=(
            "gbif_species-species",
            "gbif_occurrence-occurrence",
            "inaturalist-observations",
            "inaturalist-taxa",
            "inaturalist-controlled-terms",
            "inaturalist-places",
            "inaturalist-projects",
            "uniprot-uniprotkb",
            "ncbi-esearch-fcgi",
            "ncbi-esummary-fcgi",
            "ncbi-efetch-fcgi",
            "ncbi-elink-fcgi",
            "rcsb_data-rest",
            "rcsb_search-rcsbsearch",
            "gbif_protected-species",
            "gbif_protected-occurrence",
        ),
    ),
)
