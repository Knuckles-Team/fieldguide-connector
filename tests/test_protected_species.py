"""Protected species status, range and survey window reads: documented shapes, no live calls."""

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from fieldguide_connector.api_client import GbifProtectedApi

BASE = "https://provider.invalid"
TAXON = "2480446"

STATUS_REPLY = {
    "category": "LEAST_CONCERN",
    "usageKey": 176613023,
    "scientificName": "Haliaeetus leucocephalus (Linnaeus, 1766)",
    "code": "LC",
}
RANGE_REPLY = {
    "offset": 0,
    "limit": 1,
    "endOfRecords": False,
    "count": 117549,
    "results": [
        {"key": 5938076598, "decimalLatitude": 44.1, "decimalLongitude": -104.2}
    ],
}
WINDOW_REPLY = {
    "count": 100,
    "results": [],
    "facets": [
        {
            "field": "MONTH",
            "counts": [{"name": "4", "count": 60}, {"name": "5", "count": 40}],
        }
    ],
}


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


def _recorder(reply, status=200):
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(status, json=reply)

    return calls, handler


@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R004")
def test_threat_status_calls_its_endpoint_with_the_taxon_key():
    calls, handler = _recorder(STATUS_REPLY)
    result = GbifProtectedApi(_client(handler)).species_threat_status(key=TAXON)
    (request,) = calls
    assert request.url.path == f"/species/{TAXON}/iucnRedListCategory"
    assert result["category"] == "LEAST_CONCERN"


@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R004")
def test_range_calls_its_endpoint_with_the_taxon_key_and_geometry():
    calls, handler = _recorder(RANGE_REPLY)
    geometry = "POLYGON((-110 40,-100 40,-100 50,-110 50,-110 40))"
    result = GbifProtectedApi(_client(handler)).species_range(
        taxon_key=TAXON, geometry=geometry, limit="1"
    )
    (request,) = calls
    assert request.url.path == "/occurrence/search"
    assert dict(request.url.params) == {
        "taxonKey": TAXON,
        "geometry": geometry,
        "limit": "1",
    }
    assert result["count"] == 117549


@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R004")
def test_survey_window_returns_the_month_histogram():
    calls, handler = _recorder(WINDOW_REPLY)
    result = GbifProtectedApi(_client(handler)).species_survey_window(taxon_key=TAXON)
    (request,) = calls
    assert request.url.path == "/occurrence/search"
    assert dict(request.url.params) == {
        "taxonKey": TAXON,
        "facet": "month",
        "facetLimit": "12",
        "limit": "0",
    }
    assert [c["name"] for c in result["facets"][0]["counts"]] == ["4", "5"]


@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R004")
def test_an_empty_taxon_key_refuses_not_found_before_any_request():
    calls, handler = _recorder({})
    with pytest.raises(RefusalError) as error:
        GbifProtectedApi(_client(handler)).species_threat_status(key="")
    assert error.value.reason == "NOT_FOUND"
    assert calls == []


@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R004")
@pytest.mark.parametrize(
    "status,code",
    [(404, "NOT_FOUND"), (429, "RATE_LIMITED"), (400, "INVALID_ARGUMENT")],
)
def test_reply_errors_refuse_with_their_typed_code(status, code):
    _, handler = _recorder({}, status)
    with pytest.raises(RefusalError) as error:
        GbifProtectedApi(_client(handler)).species_threat_status(key=TAXON)
    assert error.value.reason == code


@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R004")
def test_a_blocked_surface_refuses_upstream_unavailable():
    def handler(request):
        raise httpx.ConnectError("blocked", request=request)

    with pytest.raises(RefusalError) as error:
        GbifProtectedApi(_client(handler)).species_range(taxon_key=TAXON)
    assert error.value.reason == "UPSTREAM_UNAVAILABLE"
