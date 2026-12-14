"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

RCSB_SEARCH_RCSBSEARCH_CONTRACTS = (
    ToolUseContract(
        "rcsb_search-rcsbsearch",
        (
            ToolStep(
                "rcsb_search_search_query",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
RCSB_SEARCH_RCSBSEARCH_LINKS = (
    SurfaceLink(
        "rcsb_search-rcsbsearch",
        tools=("rcsb_search_search_query",),
        prompts=("fieldguide-operator", "fieldguide-steward"),
        skills=("fieldguide-operations",),
    ),
)
