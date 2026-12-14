"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

INATURALIST_TAXA_CONTRACTS = (
    ToolUseContract(
        "inaturalist-taxa",
        (
            ToolStep(
                "inaturalist_taxon_search",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "inaturalist_taxon_by_id",
                params=("taxa_id",),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
INATURALIST_TAXA_LINKS = (
    SurfaceLink(
        "inaturalist-taxa",
        tools=("inaturalist_taxon_search", "inaturalist_taxon_by_id"),
        prompts=("fieldguide-operator", "fieldguide-steward"),
        skills=("fieldguide-operations",),
    ),
)
