"""Tests of the Fieldguide client logic. SDK behavior is tested by the SDK plugin."""

import json

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from fieldguide_connector.api_client import (
    GbifOccurrenceApi,
    GbifProtectedApi,
    GbifSpeciesApi,
    InaturalistApi,
    NcbiApi,
    RcsbDataApi,
    RcsbSearchApi,
    UniprotApi,
)
from fieldguide_connector.connector_contracts import CONTRACTS

BASE = "https://provider.invalid"


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


# (client class, method, HTTP verb, path as sent, arguments, query, body)
OPERATIONS = (
    (
        GbifSpeciesApi,
        "species_search",
        "get",
        "/species",
        {"query": "x", "limit": "x", "offset": "x"},
        {"query": "x", "limit": "x", "offset": "x"},
        None,
    ),
    (GbifSpeciesApi, "species_by_key", "get", "/species/1", {"key": "1"}, {}, None),
    (
        GbifSpeciesApi,
        "species_match",
        "get",
        "/species/match",
        {"name": "x", "verbose": "x"},
        {"name": "x", "verbose": "x"},
        None,
    ),
    (
        GbifOccurrenceApi,
        "occurrence_search",
        "get",
        "/occurrence/search",
        {"limit": "x", "offset": "x"},
        {"limit": "x", "offset": "x"},
        None,
    ),
    (
        InaturalistApi,
        "observations_search",
        "get",
        "/observations",
        {
            "taxon_id": "x",
            "lat": "x",
            "lng": "x",
            "radius": "x",
            "per_page": "x",
            "page": "x",
            "quality_grade": "x",
            "q": "x",
        },
        {
            "taxon_id": "x",
            "lat": "x",
            "lng": "x",
            "radius": "x",
            "per_page": "x",
            "page": "x",
            "quality_grade": "x",
            "q": "x",
        },
        None,
    ),
    (
        InaturalistApi,
        "observation_by_id",
        "get",
        "/observations/1",
        {"observation_id": "1"},
        {},
        None,
    ),
    (
        InaturalistApi,
        "observation_species_counts",
        "get",
        "/observations/species_counts",
        {
            "taxon_id": "x",
            "lat": "x",
            "lng": "x",
            "radius": "x",
            "per_page": "x",
            "page": "x",
        },
        {
            "taxon_id": "x",
            "lat": "x",
            "lng": "x",
            "radius": "x",
            "per_page": "x",
            "page": "x",
        },
        None,
    ),
    (
        InaturalistApi,
        "taxon_search",
        "get",
        "/taxa",
        {"q": "x", "per_page": "x", "page": "x", "rank": "x"},
        {"q": "x", "per_page": "x", "page": "x", "rank": "x"},
        None,
    ),
    (InaturalistApi, "taxon_by_id", "get", "/taxa/1", {"taxa_id": "1"}, {}, None),
    (InaturalistApi, "controlled_terms", "get", "/controlled_terms", {}, {}, None),
    (
        InaturalistApi,
        "terms_for_taxon",
        "get",
        "/controlled_terms/for_taxon",
        {"taxon_id": "x"},
        {"taxon_id": "x"},
        None,
    ),
    (
        InaturalistApi,
        "places_nearby",
        "get",
        "/places/nearby",
        {"lat": "x", "lng": "x", "name": "x"},
        {"lat": "x", "lng": "x", "name": "x"},
        None,
    ),
    (InaturalistApi, "place_by_id", "get", "/places/1", {"place_id": "1"}, {}, None),
    (
        InaturalistApi,
        "project_search",
        "get",
        "/projects",
        {"q": "x", "per_page": "x", "page": "x"},
        {"q": "x", "per_page": "x", "page": "x"},
        None,
    ),
    (
        InaturalistApi,
        "project_by_id",
        "get",
        "/projects/1",
        {"project_id": "1"},
        {},
        None,
    ),
    (
        UniprotApi,
        "uniprotkb_search",
        "get",
        "/uniprotkb/search",
        {"query": "x", "size": "x", "cursor": "x"},
        {"query": "x", "size": "x", "cursor": "x"},
        None,
    ),
    (
        UniprotApi,
        "uniprotkb_by_accession",
        "get",
        "/uniprotkb/1",
        {"accession": "1"},
        {},
        None,
    ),
    (
        UniprotApi,
        "uniprotkb_stream",
        "get",
        "/uniprotkb/stream",
        {"query": "x", "format": "x"},
        {"query": "x", "format": "x"},
        None,
    ),
    (
        NcbiApi,
        "esearch",
        "get",
        "/esearch.fcgi",
        {"db": "x", "term": "x", "retmax": "x"},
        {"db": "x", "term": "x", "retmax": "x"},
        None,
    ),
    (
        NcbiApi,
        "esummary",
        "get",
        "/esummary.fcgi",
        {"db": "x", "id": "x"},
        {"db": "x", "id": "x"},
        None,
    ),
    (
        NcbiApi,
        "efetch",
        "get",
        "/efetch.fcgi",
        {"db": "x", "id": "x", "rettype": "x", "retmode": "x"},
        {"db": "x", "id": "x", "rettype": "x", "retmode": "x"},
        None,
    ),
    (
        NcbiApi,
        "elink",
        "get",
        "/elink.fcgi",
        {"dbfrom": "x", "db": "x", "id": "x"},
        {"dbfrom": "x", "db": "x", "id": "x"},
        None,
    ),
    (
        RcsbDataApi,
        "entry_by_id",
        "get",
        "/rest/v1/core/entry/1",
        {"entry_id": "1"},
        {},
        None,
    ),
    (
        RcsbDataApi,
        "polymer_entity",
        "get",
        "/rest/v1/core/polymer_entity/1/1",
        {"entry_id": "1", "entity_id": "1"},
        {},
        None,
    ),
    (
        RcsbDataApi,
        "assembly",
        "get",
        "/rest/v1/core/assembly/1/1",
        {"entry_id": "1", "assembly_id": "1"},
        {},
        None,
    ),
    (
        RcsbDataApi,
        "chemcomp",
        "get",
        "/rest/v1/core/chemcomp/1",
        {"comp_id": "1"},
        {},
        None,
    ),
    (
        RcsbSearchApi,
        "search_query",
        "get",
        "/rcsbsearch/v2/query",
        {"json": "x"},
        {"json": "x"},
        None,
    ),
    (
        GbifProtectedApi,
        "species_threat_status",
        "get",
        "/species/1/iucnRedListCategory",
        {"key": "1"},
        {},
        None,
    ),
    (
        GbifProtectedApi,
        "species_range",
        "get",
        "/occurrence/search",
        {"taxon_key": "x", "geometry": "x", "limit": "x", "offset": "x"},
        {"taxonKey": "x", "geometry": "x", "limit": "x", "offset": "x"},
        None,
    ),
    (
        GbifProtectedApi,
        "species_survey_window",
        "get",
        "/occurrence/search",
        {"taxon_key": "x", "geometry": "x"},
        {
            "taxonKey": "x",
            "geometry": "x",
            "facet": "month",
            "facetLimit": "12",
            "limit": "0",
        },
        None,
    ),
)

# (status, refusal code) an error reply maps to
MAPPED = (
    (429, "RATE_LIMITED"),
    (401, "AUTH_FAILED"),
    (403, "AUTH_FAILED"),
    (404, "NOT_FOUND"),
    (400, "INVALID_ARGUMENT"),
    (422, "INVALID_ARGUMENT"),
)

# (failure, refusal code) a transport failure maps to
TRANSPORT = (
    (httpx.TimeoutException, "TIMEOUT"),
    (httpx.ConnectError, "UPSTREAM_UNAVAILABLE"),
)


# spec: CONN-FIELDGUIDE-CONNECTOR-R001
@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R001")
@pytest.mark.parametrize("case", OPERATIONS)
def test_each_operation_calls_its_endpoint(case):
    client, name, verb, path, args, query, body = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    getattr(client(_client(handler)), name)(**args)
    (request,) = calls
    assert request.method == verb.upper()
    assert request.url.path == path
    assert dict(request.url.params) == query
    if body is None:
        assert request.content == b""
    else:
        assert json.loads(request.content) == body


# spec: CONN-FIELDGUIDE-CONNECTOR-R002
@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R002")
@pytest.mark.parametrize("status,code", MAPPED)
def test_an_error_reply_refuses_with_its_typed_code(status, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        return httpx.Response(status, json={"error": "the provider refused the call"})

    client = GbifSpeciesApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-FIELDGUIDE-CONNECTOR-R002
@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R002")
@pytest.mark.parametrize("failure,code", TRANSPORT)
def test_a_transport_failure_refuses_with_its_typed_code(failure, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        raise failure("the provider never answered")

    client = GbifSpeciesApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-FIELDGUIDE-CONNECTOR-R002
@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"


# (client class, method, arguments with the path argument empty)
GUARDED = (
    (GbifSpeciesApi, "species_by_key", {"key": ""}),
    (InaturalistApi, "observation_by_id", {"observation_id": ""}),
    (InaturalistApi, "taxon_by_id", {"taxa_id": ""}),
    (InaturalistApi, "place_by_id", {"place_id": ""}),
    (InaturalistApi, "project_by_id", {"project_id": ""}),
    (UniprotApi, "uniprotkb_by_accession", {"accession": ""}),
    (RcsbDataApi, "entry_by_id", {"entry_id": ""}),
    (RcsbDataApi, "polymer_entity", {"entry_id": "", "entity_id": ""}),
    (RcsbDataApi, "assembly", {"entry_id": "", "assembly_id": ""}),
    (RcsbDataApi, "chemcomp", {"comp_id": ""}),
    (GbifProtectedApi, "species_threat_status", {"key": ""}),
)


# spec: CONN-FIELDGUIDE-CONNECTOR-R002
@pytest.mark.spec("CONN-FIELDGUIDE-CONNECTOR-R002")
@pytest.mark.parametrize("case", GUARDED)
def test_an_empty_id_refuses_with_not_found(case):
    client, name, args = case
    declared = {
        refusal.code
        for contract in CONTRACTS
        for step in contract.steps
        for refusal in step.refusals
    }
    assert "NOT_FOUND" in declared
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    with pytest.raises(RefusalError) as error:
        getattr(client(_client(handler)), name)(**args)
    assert error.value.reason == "NOT_FOUND"
    assert calls == []
