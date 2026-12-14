"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

NCBI_ELINK_FCGI_CONTRACTS = (
    ToolUseContract(
        "ncbi-elink-fcgi",
        (
            ToolStep(
                "ncbi_elink",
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
NCBI_ELINK_FCGI_LINKS = (
    SurfaceLink(
        "ncbi-elink-fcgi",
        tools=("ncbi_elink",),
        prompts=("fieldguide-operator", "fieldguide-steward"),
        skills=("fieldguide-operations",),
    ),
)
