"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

GBIF_PROTECTED_OCCURRENCE_CONTRACTS = (
    ToolUseContract(
        "gbif_protected-occurrence",
        (
            ToolStep(
                "gbif_protected_species_range",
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
                "gbif_protected_species_survey_window",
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
GBIF_PROTECTED_OCCURRENCE_LINKS = (
    SurfaceLink(
        "gbif_protected-occurrence",
        tools=("gbif_protected_species_range", "gbif_protected_species_survey_window"),
        prompts=("fieldguide-operator", "fieldguide-steward"),
        skills=("fieldguide-operations",),
    ),
)
