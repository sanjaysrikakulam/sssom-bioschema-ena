# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 91 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 6, `skos:narrowMatch` 33, `skos:relatedMatch` 1

No-match rows: 44 unmapped source properties, 4 target fields without a source.

Target status counts: conditional 37, direct 1, external 3, gap 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure/DefinedTerm → name; Text/URL as label) ; precedence: this row first, then anatomicalSystem / anatomicalSystem: anatomicalSystem (AnatomicalSystem/DefinedTerm → name) ; used only if anatomicalStructure is absent (precedence 2) |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text, DefinedTerm.name) → one of the 23 lifestage values (value list in the checklist XML) ; QuantitativeValue (a numeric age) feeds nothing ; value outside the list goes to the submitter |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (relatedMatch, conditional) | project: project(ResearchProject).name → text ; precedence 1; studyTitle is precedence 2 / studyTitle: studyTitle (Text) → text ; precedence 2: only if no project name is available |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person.name or Organization.name; text) ; several collectors → one text (converter notes not wanted) |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date/DateTime → ISO 8601 text, truncation allowed) ; default field: goes here unless the record or submitter shows it is the original collection date of a zoo/botanic garden/culture-collection specimen (then original_collection_date; protocol/conventions.md C2) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin(GeoCoordinates).latitude, or locationOfOrigin(Place).geo(GeoCoordinates).latitude → decimal degrees (WGS 84) ; only a GeoCoordinates point (not a GeoShape) ; joint with the longitude row ; ordinary field: default unless the original-collection rule C2 applies |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin(GeoCoordinates).longitude, or locationOfOrigin(Place).geo(GeoCoordinates).longitude → decimal degrees (WGS 84) ; only a GeoCoordinates point ; joint with the latitude row |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin(Place).address(PostalAddress).addressRegion + addressLocality → "region, locality" ; fallback: Place.name or the Text value as written ; the Place or Text must name a region and locality, otherwise the submitter completes it |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text as is; DefinedTerm → name; URL (e.g. an ENVO IRI) → label of the term) ; ENVO terms preferred by the target |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text → as is; DefinedTerm → its name; URL → label of the term, no text then submitter) ; the entry must be a sex of the individual the sample was taken from |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin(Place).address(PostalAddress).addressCountry (Country.name, ISO 3166 code or name) → name from the INSDC country list (294 values in the checklist) ; a sea has no source path and goes to the submitter |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector(Organization).name + address ; or collector(Person).affiliation(Organization).name + address ; same agent as the collected_by row (one agent per role) |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional) | isRelatedTo: isRelatedTo (link to a Sample/CreativeWork/Text/URL) → the voucher identifier institution_code:collection_code:voucher_id of the specimen that remains after sequencing ; only if the submitter confirms the relation kind for this link; the identifier is the linked item's own, never this record's (conventions C3) ; one link feeds one target |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, isPartOf, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 24, direct 1, external 3, gap 1

## Worked example

See `worked_example.md` (next to this report).
