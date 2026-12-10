# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 92 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:narrowMatch` 30, `skos:relatedMatch` 1

No-match rows: 44 unmapped source properties, 9 target fields without a source.

Target status counts: conditional 31, direct 1, external 9, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure → .name; URL or DefinedTerm → its name) ; precedence: this row first, then the anatomicalSystem row; one value per sample ; only a value naming an organ or tissue, not a cell type / anatomicalSystem: anatomicalSystem (AnatomicalSystem → .name; URL or DefinedTerm → its name) ; used only when the anatomicalStructure row gives no value ; one value per sample |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text \| DefinedTerm → .name \| QuantitativeValue → text of value and unit) → one of the 23 lifestage values ; conditional: only a value that matches the target's value list |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (relatedMatch, conditional) | project: project (ResearchProject → .name) ; precedence: this row first, then the studyTitle row ; conditional: a project without a name is skipped / studyTitle: studyTitle (Text) → Text ; used only when the project row gives no value ; the submitter confirms that the study is the project within which sequencing was organized |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person \| Organization → .name) ; conditional: an agent without a name is skipped |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date \| DateTime → ISO 8601 text, right-truncated as the target allows) ; conditional (event routing): this default row takes the value unless the record or submitter shows it belongs to an earlier, original collection, which goes to the original_collection_date row instead; one date never feeds both |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → GeoCoordinates.latitude (also via Place.geo when that is a GeoCoordinates) → decimal degrees WGS84 ; only a single point (a GeoCoordinates), not a line or area; a GeoShape line goes to the start/end rows ; joint with the longitude row (both from the same point, or neither) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → GeoCoordinates.longitude (also via Place.geo when that is a GeoCoordinates) → decimal degrees WGS84 ; single point only ; joint with the latitude row |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address (PostalAddress) → addressRegion followed by addressLocality as one text; a Text value is taken as it is ; conditional: only when at least a region or a locality is present |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text \| URL \| DefinedTerm → .name or its URL text) ; conditional: an EnvO term is preferred by the target; free text is accepted |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text \| URL \| DefinedTerm; DefinedTerm → .name; URL → its text) ; conditional: the value must identify a sex; an object without a name is skipped |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin → Place.address (PostalAddress) → addressCountry (Country → .name, or Text; ISO 3166 code → country name) → INSDC country list entry ; lookup: the INSDC list (294 values) is needed to translate codes and names; the list is not pinned (see NOTES.md) |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector → institution name: Organization → .name; Person → .affiliation (Organization) → .name; the address is added from the organization's address when present ; conditional: only when an institution can be named; same collector agent as the collected_by row |
| specimen_voucher | recommended | **external** | — | Identifier of the physical specimen remaining after sequencing, in institution:collection:id form; recommended field. The specimen is a related object whose identifier is its own, not the record's; coincides with the record only for some samples. Candidate: identifier or alternateIdentifier with a project key 'specimen_voucher' (not asserted; open question in NOTES.md). |

### Source properties without a target in `enachecklist:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, studyID, conditionsOfAccess, ethics, sampleAvailability, hasPart, isPartOf, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 20, direct 1, external 8

## Worked example

See `worked_example.md` (next to this report).
