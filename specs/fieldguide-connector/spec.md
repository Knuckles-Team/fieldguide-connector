# CONN-FIELDGUIDE-CONNECTOR — Fieldguide connector

Owner: fieldguide-connector.

## Outcome

The Fieldguide connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Fieldguide.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Fieldguide operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Fieldguide tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Fieldguide upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Fieldguide record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Which fieldguide taxa and observations overlap the flood hazard zones, parcels and ground conditions that breakwater, deedline and stratigraph track for a land plan?

- Join keys: occurrence lat/lng and GBIF key to parcel geometry; taxon key to range polygon
- OWL: GbifOccurrence observedInRegion core:Region; InaturalistObservation observedAtPlace core:Place; GbifSpecies taxonRangeRegion core:Region
- SHACL: every occurrence carries a place or region; every species range names a region
- UQL: SELECT ?occ ?region WHERE { ?occ a fg:GbifOccurrence ; fg:observedInRegion ?region }

The join properties the ontology declares for this question:

- `:observedInRegion` joins `:GbifOccurrence` onto the declared core class `core:Region`.
- `:observedAtPlace` joins `:InaturalistObservation` onto the declared core class `core:Place`.
- `:taxonRangeRegion` joins `:GbifSpecies` onto the declared core class `core:Region`.

### CQ-2 Which fieldguide proteins and sequences are the molecular biology behind the compounds periodica catalogs, resolved through concordance identities?

- Join keys: UniProt accession and NCBI UID to ChEMBL target; concordance QID cross-refs
- OWL: UniprotEntry taxonOrigin core:Taxon; NcbiRecord referencesTaxon core:Taxon
- SHACL: every protein entry names its source taxon; every NCBI record resolves to a taxon or entity
- UQL: SELECT ?p ?t WHERE { ?p a fg:UniprotEntry ; fg:taxonOrigin ?t }

The join properties the ontology declares for this question:

- `:taxonOrigin` joins `:UniprotEntry` onto the declared core class `core:Taxon`.
- `:referencesTaxon` joins `:NcbiRecord` onto the declared core class `core:Taxon`.

### CQ-3 Which RCSB structures correspond to the chemical entities periodica catalogs and concordance identifies?

- Join keys: PDB entry id and chemcomp id to InChIKey and CAS via concordance
- OWL: RcsbEntry describesChemicalEntity core:ChemicalEntityTerm; RcsbSearchResult searchHits core:SearchResult
- SHACL: every structure entry links at least one chemical entity term
- UQL: SELECT ?e ?c WHERE { ?e a fg:RcsbEntry ; fg:describesChemicalEntity ?c }

The join properties the ontology declares for this question:

- `:describesChemicalEntity` joins `:RcsbEntry` onto the declared core class `core:ChemicalEntityTerm`.
- `:searchHits` joins `:RcsbSearchResult` onto the declared core class `core:SearchResult`.

### CQ-4 Where do protected species ranges (GBIF-hosted IUCN data) intersect the wetlands, soils and communities that stratigraph and townsquare map?

- Join keys: GBIF dataset and taxon key to wetland polygon and community geography
- OWL: GbifSpecies protectedRangeRegion core:Region
- SHACL: every protected range record names the region it applies to
- UQL: SELECT ?s ?r WHERE { ?s a fg:GbifSpecies ; fg:protectedRangeRegion ?r }

The join properties the ontology declares for this question:

- `:protectedRangeRegion` joins `:GbifSpecies` onto the declared core class `core:Region`.

### CQ-5 Which protected species ranges and survey windows apply to the wetlands and flood zones that stratigraph and breakwater map?

- Join keys: GBIF taxon key and occurrence geometry to wetland polygon and flood zone
- OWL: ProtectedSpeciesRange speciesRangeRegion core:Region
- SHACL: every protected species range names the region it covers
- UQL: SELECT ?p ?r WHERE { ?p a fg:ProtectedSpeciesRange ; fg:speciesRangeRegion ?r }

The join properties the ontology declares for this question:

- `:speciesRangeRegion` joins `:ProtectedSpeciesRange` onto the declared core class `core:Region`.
