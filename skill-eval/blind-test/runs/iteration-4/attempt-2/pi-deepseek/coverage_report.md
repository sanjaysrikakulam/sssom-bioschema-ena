# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.2 · 89 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 7, `skos:relatedMatch` 16

No-match rows: 45 unmapped source properties, 18 target fields without a source.

Target status counts: conditional 20, direct 4, external 18

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: Write the anatomical structure (organ or tissue) as its label or name → organism_part text; the target also accepts anatomical systems and substances, so an organ/tissue is a narrower value of the broader target field; the target is single-valued, so when the record names several structures the submitter chooses one. / anatomicalSystem: Use only when anatomicalStructure yields no usable value; write the anatomical system (e.g. circulatory, digestive) as its label → organism_part text; a system is a coarser part of organism anatomy; if both properties are present, anatomicalStructure wins; conflict → submitter. |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Write the life stage at the time of collection as one of the 23 ERC000053 lifestage values; map a Text/DefinedTerm label or a QuantitativeValue age to an allowed stage only when the match is unambiguous; an age or free-text stage that fits no allowed value, or a stage recorded after collection (e.g. a later lab stage), → submitter, never the nearest allowed value. |
| project name | mandatory | **direct** | project (exactMatch, direct), studyTitle (exactMatch, direct) | project: Precedence 1: write ResearchProject.name (or its label) as project_name; if the project object has no usable name, the studyTitle row applies; if both rows yield verified but different values, → submitter. / studyTitle: Precedence 2: use only when the project row yields no usable name; write the study title as project_name; if both rows yield verified but different values, → submitter. |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Write the collector as its name: Person.name or Organization.name; keep multiple collectors as separate entries joined with '; ' because the target is single-valued; if the joined value would lose a collector or the record gives only a URL, → submitter. |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Write the Date/DateTime as an ISO 8601 date or right-truncated date accepted by the target regex (YYYY, YYYY-MM, YYYY-MM-DD, optional time and offset); a value the regex rejects (e.g. fractional seconds or an interval the target cannot store) → submitter; never truncate meaning silently. |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Default (the sample was collected at this place, not a zoo/botanic/culture specimen with a separate origin): take locationOfOrigin.latitude from a GeoCoordinates value, convert to decimal degrees in WGS84 (latitude within -90..90), validate against the target regex; a Place/Text without coordinates, a non-WGS84 datum, or a value outside the range or regex → submitter; if the record declares a zoo/botanic/culture origin, this row yields no value and original_geographic_location_latitude applies (S1). |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Default (the sample was collected at this place, not a zoo/botanic/culture specimen with a separate origin): take locationOfOrigin.longitude from a GeoCoordinates value, convert to decimal degrees in WGS84 (longitude within -180..180), validate against the target regex; a Place/Text without coordinates, a non-WGS84 datum, or a value outside the range or regex → submitter; if the record declares a zoo/botanic/culture origin, this row yields no value and original_geographic_location_longitude applies (S1). |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Default (ordinary collection event): from Place.address.addressRegion + addressLocality, Place.name, or the free text, write 'region \| locality' (least to most specific) or the text as given; a GeoCoordinates-only value → submitter; if the record declares a zoo/botanic/culture origin, no value here and original_geographic_location applies (S1). |
| habitat | mandatory | **direct** | environmentalSystem (exactMatch, direct) | environmentalSystem: Write the habitat description as text; a DefinedTerm or URL is written as its label/name; prefer the EnvO term name where the source provides one; an empty value → no value. |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: Write the biological sex as text; a DefinedTerm or URL is written as its label/name; the target has no value list; the value must describe the organism's biological sex (not gender identity); an unclear or missing value → submitter. |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Default (ordinary collection event): take the country from Place.address.addressCountry or the leading country in the free text; normalise to one of the 294 INSDC country/sea names; an unmatched or ambiguous name → submitter, never the nearest country; if the record declares a zoo/botanic/culture origin, no value here and original_geographic_location applies (S1). |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Only when the collector value is an Organization, or the record gives the collecting Person's institutional affiliation; write the organisation name, plus its address when present, as 'Institute Name, Institute Address'; a Person with no stated affiliation → submitter supplies collecting_institution (protocol/conventions.md S4). |
| specimen_voucher | recommended | **external** | — | Specimen voucher identifier. No BioSchemas voucher property; identifier/alternateIdentifier have no voucher type selector. The submitter supplies it. |

### Source properties without a target in `ERC000053:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 11, direct 1, external 17

## Worked example

See `worked_example.md` (next to this report).
