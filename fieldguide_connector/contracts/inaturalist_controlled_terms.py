"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

INATURALIST_CONTROLLED_TERMS_CONTRACTS = (
    ToolUseContract(
        "inaturalist-controlled-terms",
        (
            ToolStep(
                "inaturalist_controlled_terms",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "inaturalist_terms_for_taxon",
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
INATURALIST_CONTROLLED_TERMS_LINKS = (
    SurfaceLink(
        "inaturalist-controlled-terms",
        tools=("inaturalist_controlled_terms", "inaturalist_terms_for_taxon"),
        prompts=("fieldguide-operator", "fieldguide-steward"),
        skills=("fieldguide-operations",),
    ),
)
