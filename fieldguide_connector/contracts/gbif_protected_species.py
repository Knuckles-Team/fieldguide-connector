"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

GBIF_PROTECTED_SPECIES_CONTRACTS = (
    ToolUseContract(
        "gbif_protected-species",
        (
            ToolStep(
                "gbif_protected_species_threat_status",
                params=("key",),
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
GBIF_PROTECTED_SPECIES_LINKS = (
    SurfaceLink(
        "gbif_protected-species",
        tools=("gbif_protected_species_threat_status",),
        prompts=("fieldguide-operator", "fieldguide-steward"),
        skills=("fieldguide-operations",),
    ),
)
