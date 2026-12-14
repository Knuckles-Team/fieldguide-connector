"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

NCBI_ESUMMARY_FCGI_CONTRACTS = (
    ToolUseContract(
        "ncbi-esummary-fcgi",
        (
            ToolStep(
                "ncbi_esummary",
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
NCBI_ESUMMARY_FCGI_LINKS = (
    SurfaceLink(
        "ncbi-esummary-fcgi",
        tools=("ncbi_esummary",),
        prompts=("fieldguide-operator", "fieldguide-steward"),
        skills=("fieldguide-operations",),
    ),
)
