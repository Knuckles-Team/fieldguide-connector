"""The Fieldguide API operations, generated from the connector brief.

The SDK serves one MCP tool per public method, one prefix per upstream. The HTTP
verb in each docstring sets the tool's risk class: GET is read-only, PUT and POST
write, DELETE is destructive and asks the caller to confirm.
"""

from typing import Any

import httpx
from scion_sdk.exceptions import RefusalError


def _compact(values: dict[str, Any]) -> dict[str, Any]:
    """The arguments the caller set; an unset optional argument is not sent."""
    return {key: value for key, value in values.items() if value is not None}


def _result(response: Any) -> dict[str, Any]:
    """The decoded body, or an empty object for a reply with no body."""
    return response.json() if getattr(response, "content", b"") else {}


def _send(call: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
    """One request: transport failures and error replies become the typed refusals."""
    try:
        response = call(*args, **kwargs)
    except httpx.TimeoutException:
        raise RefusalError("TIMEOUT", "the call exceeded its bound") from None
    except httpx.RequestError:
        raise RefusalError(
            "UPSTREAM_UNAVAILABLE", "the upstream is unreachable"
        ) from None
    if response.status_code == 429:
        raise RefusalError("RATE_LIMITED", "the upstream rate limited the call")
    if response.status_code in (401, 403):
        raise RefusalError("AUTH_FAILED", "the upstream refused the credential")
    if response.status_code == 404:
        raise RefusalError("NOT_FOUND", "no record has the id")
    if response.status_code in (400, 422):
        raise RefusalError("INVALID_ARGUMENT", "the upstream refused the arguments")
    return _result(response)


def _require_id(value: Any, name: str = "id") -> None:
    """Refuse an empty path argument with the code `connector_contracts.py` declares, before any request."""
    if value is None or value == "":
        raise RefusalError("NOT_FOUND", f"the {name} is empty, so no record has it")


class GbifSpeciesApi:
    """One method per Fieldguide Gbif Species API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def species_search(
        self,
        query: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
    ) -> dict[str, Any]:
        """GET /species: Search the GBIF backbone by name or query."""
        return _send(
            self._http.get,
            "/species",
            params=_compact({"query": query, "limit": limit, "offset": offset}),
        )

    def species_by_key(self, key: str) -> dict[str, Any]:
        """GET /species/{key}: Fetch one GBIF backbone species by usage key."""
        _require_id(key, "key")
        return _send(
            self._http.get,
            f"/species/{key}",
        )

    def species_match(
        self, name: str | None = None, verbose: str | None = None
    ) -> dict[str, Any]:
        """GET /species/match: Match a scientific name against the GBIF backbone."""
        return _send(
            self._http.get,
            "/species/match",
            params=_compact({"name": name, "verbose": verbose}),
        )


class GbifOccurrenceApi:
    """One method per Fieldguide Gbif Occurrence API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def occurrence_search(
        self, limit: str | None = None, offset: str | None = None
    ) -> dict[str, Any]:
        """GET /occurrence/search: Search GBIF occurrence records."""
        return _send(
            self._http.get,
            "/occurrence/search",
            params=_compact({"limit": limit, "offset": offset}),
        )


class InaturalistApi:
    """One method per Fieldguide Inaturalist API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def observations_search(
        self,
        taxon_id: str | None = None,
        lat: str | None = None,
        lng: str | None = None,
        radius: str | None = None,
        per_page: str | None = None,
        page: str | None = None,
        quality_grade: str | None = None,
        q: str | None = None,
    ) -> dict[str, Any]:
        """GET /observations: Search iNaturalist observations."""
        return _send(
            self._http.get,
            "/observations",
            params=_compact(
                {
                    "taxon_id": taxon_id,
                    "lat": lat,
                    "lng": lng,
                    "radius": radius,
                    "per_page": per_page,
                    "page": page,
                    "quality_grade": quality_grade,
                    "q": q,
                }
            ),
        )

    def observation_by_id(self, observation_id: str) -> dict[str, Any]:
        """GET /observations/{id}: Fetch one observation by id."""
        _require_id(observation_id, "observation_id")
        return _send(
            self._http.get,
            f"/observations/{observation_id}",
        )

    def observation_species_counts(
        self,
        taxon_id: str | None = None,
        lat: str | None = None,
        lng: str | None = None,
        radius: str | None = None,
        per_page: str | None = None,
        page: str | None = None,
    ) -> dict[str, Any]:
        """GET /observations/species_counts: Species counts under observation filters."""
        return _send(
            self._http.get,
            "/observations/species_counts",
            params=_compact(
                {
                    "taxon_id": taxon_id,
                    "lat": lat,
                    "lng": lng,
                    "radius": radius,
                    "per_page": per_page,
                    "page": page,
                }
            ),
        )

    def taxon_search(
        self,
        q: str | None = None,
        per_page: str | None = None,
        page: str | None = None,
        rank: str | None = None,
    ) -> dict[str, Any]:
        """GET /taxa: Search iNaturalist taxa."""
        return _send(
            self._http.get,
            "/taxa",
            params=_compact({"q": q, "per_page": per_page, "page": page, "rank": rank}),
        )

    def taxon_by_id(self, taxa_id: str) -> dict[str, Any]:
        """GET /taxa/{id}: Fetch one taxon by id."""
        _require_id(taxa_id, "taxa_id")
        return _send(
            self._http.get,
            f"/taxa/{taxa_id}",
        )

    def controlled_terms(self) -> dict[str, Any]:
        """GET /controlled_terms: List iNaturalist controlled terms."""
        return _send(
            self._http.get,
            "/controlled_terms",
        )

    def terms_for_taxon(self, taxon_id: str | None = None) -> dict[str, Any]:
        """GET /controlled_terms/for_taxon: Controlled terms for one taxon."""
        return _send(
            self._http.get,
            "/controlled_terms/for_taxon",
            params=_compact({"taxon_id": taxon_id}),
        )

    def places_nearby(
        self, lat: str | None = None, lng: str | None = None, name: str | None = None
    ) -> dict[str, Any]:
        """GET /places/nearby: Nearby iNaturalist places."""
        return _send(
            self._http.get,
            "/places/nearby",
            params=_compact({"lat": lat, "lng": lng, "name": name}),
        )

    def place_by_id(self, place_id: str) -> dict[str, Any]:
        """GET /places/{id}: iNaturalist place details."""
        _require_id(place_id, "place_id")
        return _send(
            self._http.get,
            f"/places/{place_id}",
        )

    def project_search(
        self, q: str | None = None, per_page: str | None = None, page: str | None = None
    ) -> dict[str, Any]:
        """GET /projects: Search iNaturalist projects."""
        return _send(
            self._http.get,
            "/projects",
            params=_compact({"q": q, "per_page": per_page, "page": page}),
        )

    def project_by_id(self, project_id: str) -> dict[str, Any]:
        """GET /projects/{id}: iNaturalist project details."""
        _require_id(project_id, "project_id")
        return _send(
            self._http.get,
            f"/projects/{project_id}",
        )


class UniprotApi:
    """One method per Fieldguide Uniprot API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def uniprotkb_search(
        self,
        query: str | None = None,
        size: str | None = None,
        cursor: str | None = None,
    ) -> dict[str, Any]:
        """GET /uniprotkb/search: Search UniProtKB."""
        return _send(
            self._http.get,
            "/uniprotkb/search",
            params=_compact({"query": query, "size": size, "cursor": cursor}),
        )

    def uniprotkb_by_accession(self, accession: str) -> dict[str, Any]:
        """GET /uniprotkb/{accession}: Fetch one UniProtKB entry."""
        _require_id(accession, "accession")
        return _send(
            self._http.get,
            f"/uniprotkb/{accession}",
        )

    def uniprotkb_stream(
        self, query: str | None = None, format: str | None = None
    ) -> dict[str, Any]:
        """GET /uniprotkb/stream: Stream entries matching a query."""
        return _send(
            self._http.get,
            "/uniprotkb/stream",
            params=_compact({"query": query, "format": format}),
        )


class NcbiApi:
    """One method per Fieldguide Ncbi API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def esearch(
        self, db: str | None = None, term: str | None = None, retmax: str | None = None
    ) -> dict[str, Any]:
        """GET /esearch.fcgi: Search an NCBI database."""
        return _send(
            self._http.get,
            "/esearch.fcgi",
            params=_compact({"db": db, "term": term, "retmax": retmax}),
        )

    def esummary(self, db: str | None = None, id: str | None = None) -> dict[str, Any]:
        """GET /esummary.fcgi: Summaries for NCBI unique identifiers."""
        return _send(
            self._http.get,
            "/esummary.fcgi",
            params=_compact({"db": db, "id": id}),
        )

    def efetch(
        self,
        db: str | None = None,
        id: str | None = None,
        rettype: str | None = None,
        retmode: str | None = None,
    ) -> dict[str, Any]:
        """GET /efetch.fcgi: Fetch records from an NCBI database."""
        return _send(
            self._http.get,
            "/efetch.fcgi",
            params=_compact(
                {"db": db, "id": id, "rettype": rettype, "retmode": retmode}
            ),
        )

    def elink(
        self, dbfrom: str | None = None, db: str | None = None, id: str | None = None
    ) -> dict[str, Any]:
        """GET /elink.fcgi: Link records between two NCBI databases."""
        return _send(
            self._http.get,
            "/elink.fcgi",
            params=_compact({"dbfrom": dbfrom, "db": db, "id": id}),
        )


class RcsbDataApi:
    """One method per Fieldguide Rcsb Data API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def entry_by_id(self, entry_id: str) -> dict[str, Any]:
        """GET /rest/v1/core/entry/{entry_id}: Structure entry metadata by PDB id."""
        _require_id(entry_id, "entry_id")
        return _send(
            self._http.get,
            f"/rest/v1/core/entry/{entry_id}",
        )

    def polymer_entity(self, entry_id: str, entity_id: str) -> dict[str, Any]:
        """GET /rest/v1/core/polymer_entity/{entry_id}/{entity_id}: Polymer entity description."""
        _require_id(entry_id, "entry_id")
        _require_id(entity_id, "entity_id")
        return _send(
            self._http.get,
            f"/rest/v1/core/polymer_entity/{entry_id}/{entity_id}",
        )

    def assembly(self, entry_id: str, assembly_id: str) -> dict[str, Any]:
        """GET /rest/v1/core/assembly/{entry_id}/{assembly_id}: Structural assembly description."""
        _require_id(entry_id, "entry_id")
        _require_id(assembly_id, "assembly_id")
        return _send(
            self._http.get,
            f"/rest/v1/core/assembly/{entry_id}/{assembly_id}",
        )

    def chemcomp(self, comp_id: str) -> dict[str, Any]:
        """GET /rest/v1/core/chemcomp/{comp_id}: Chemical component (ligand) description."""
        _require_id(comp_id, "comp_id")
        return _send(
            self._http.get,
            f"/rest/v1/core/chemcomp/{comp_id}",
        )


class RcsbSearchApi:
    """One method per Fieldguide Rcsb Search API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def search_query(self, json: str | None = None) -> dict[str, Any]:
        """GET /rcsbsearch/v2/query: Structure search; pass the raw RCSB query object as the json query parameter. Verified live in GET form, which avoids the body-wrapping gap a POST body would hi."""
        return _send(
            self._http.get,
            "/rcsbsearch/v2/query",
            params=_compact({"json": json}),
        )


class GbifProtectedApi:
    """One method per Fieldguide Gbif Protected API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def species_threat_status(self, key: str) -> dict[str, Any]:
        """GET /species/{key}/iucnRedListCategory: Red List threat category of one GBIF backbone species."""
        _require_id(key, "key")
        return _send(
            self._http.get,
            f"/species/{key}/iucnRedListCategory",
        )

    def species_range(
        self,
        taxon_key: str | None = None,
        geometry: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
    ) -> dict[str, Any]:
        """GET /occurrence/search: Occurrence records of one taxon inside a WKT geometry (the occurrence range)."""
        return _send(
            self._http.get,
            "/occurrence/search",
            params=_compact(
                {
                    "taxonKey": taxon_key,
                    "geometry": geometry,
                    "limit": limit,
                    "offset": offset,
                }
            ),
        )

    def species_survey_window(
        self, taxon_key: str | None = None, geometry: str | None = None
    ) -> dict[str, Any]:
        """GET /occurrence/search: Occurrence facets of one taxon; facet=month with limit=0 returns the month histogram (the survey window)."""
        return _send(
            self._http.get,
            "/occurrence/search",
            params=_compact(
                {
                    "facet": "month",
                    "facetLimit": 12,
                    "limit": 0,
                    "taxonKey": taxon_key,
                    "geometry": geometry,
                }
            ),
        )
