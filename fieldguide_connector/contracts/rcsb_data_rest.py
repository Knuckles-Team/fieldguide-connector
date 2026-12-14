"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

RCSB_DATA_REST_CONTRACTS = (
    ToolUseContract(
        "rcsb_data-rest",
        (
            ToolStep(
                "rcsb_data_entry_by_id",
                params=("entry_id",),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "rcsb_data_polymer_entity",
                params=("entry_id", "entity_id"),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "rcsb_data_assembly",
                params=("entry_id", "assembly_id"),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "rcsb_data_chemcomp",
                params=("comp_id",),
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
RCSB_DATA_REST_LINKS = (
    SurfaceLink(
        "rcsb_data-rest",
        tools=(
            "rcsb_data_entry_by_id",
            "rcsb_data_polymer_entity",
            "rcsb_data_assembly",
            "rcsb_data_chemcomp",
        ),
        prompts=("fieldguide-operator", "fieldguide-steward"),
        skills=("fieldguide-operations",),
    ),
)
