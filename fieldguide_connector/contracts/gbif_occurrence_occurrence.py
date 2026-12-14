"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

GBIF_OCCURRENCE_OCCURRENCE_CONTRACTS = (
    ToolUseContract(
        "gbif_occurrence-occurrence",
        (
            ToolStep(
                "gbif_occurrence_occurrence_search",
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
GBIF_OCCURRENCE_OCCURRENCE_LINKS = (
    SurfaceLink(
        "gbif_occurrence-occurrence",
        tools=("gbif_occurrence_occurrence_search",),
        prompts=("fieldguide-operator", "fieldguide-steward"),
        skills=("fieldguide-operations",),
    ),
)
