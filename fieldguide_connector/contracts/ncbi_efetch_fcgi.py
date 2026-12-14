"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

NCBI_EFETCH_FCGI_CONTRACTS = (
    ToolUseContract(
        "ncbi-efetch-fcgi",
        (
            ToolStep(
                "ncbi_efetch",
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
NCBI_EFETCH_FCGI_LINKS = (
    SurfaceLink(
        "ncbi-efetch-fcgi",
        tools=("ncbi_efetch",),
        prompts=("fieldguide-operator", "fieldguide-steward"),
        skills=("fieldguide-operations",),
    ),
)
