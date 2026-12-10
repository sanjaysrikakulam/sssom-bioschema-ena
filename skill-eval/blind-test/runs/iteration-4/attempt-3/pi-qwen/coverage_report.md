# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053 (Tree of Life Checklist)

File: `biosample-0.2-draft_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 87 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 2, `skos:exactMatch` 7, `skos:relatedMatch` 12

No-match rows: 44 unmapped source properties, 21 target fields without a source.

Target status counts: conditional 20, direct 1, external 21

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure/URL/DefinedTerm); take the label of the organ or tissue, e.g. 'leaf', 'root', 'blood'; → free text, no fixed list; a value that names cells or a cell line → no value (organism_part 'excludes cells'), the submitter supplies the part; several structures → the one the sample was collected from, else the submitter chooses. |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text/QuantitativeValue/DefinedTerm); take the label, e.g. 'adult', 'juvenile', 'larva'; → must be one of the 23 allowed lifestage values, else no value and the submitter supplies lifestage (never the closest allowed value); QuantitativeValue → its value+unit text → usually no allowed value → submitter; two stage values → submitter. |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (closeMatch, conditional) | project: project (ResearchProject); the project's name (ResearchProject.name; no name → no value, the submitter says); → free text (the field is multiple); several projects → one entry per project (list); the studyTitle row applies only when this row yields no verified value (precedence: project first — it is the project itself, not a study title, convention C6). / studyTitle: studyTitle (Text); copy the text; applies only when the project row yields no verified value (precedence per convention C6: the project's own name first, the study title as fallback); several studies → the field is multiple, list them; a study title that the record also carries as a distinct project name → the project name is used. |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person\|Organization); the whole value written as its name (Person.name or Organization.name; both → 'Name, Name'; no name → no value, the submitter says); the field accepts names of persons or institutes, so the object form is representation-only. |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date\|DateTime); → ISO 8601 text; an interval value (e.g. a year or month only) is allowed by the target regex (right-truncated dates are valid); a DateTime with fractional seconds → not storable → the submitter supplies the field (never truncated); a DateTime with a time-zone offset is accepted as-is by the regex (Z or +hh[:mm]); two values or a value shown to belong to a different event → the submitter says first (event routing, convention C3); the value must be a real calendar date as well as matching the regex. |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: locationOfOrigin; only when the value is a GeoCoordinates (a Text/Place name feeds the region row, not this one); path GeoCoordinates.latitude; → decimal degrees, WGS84 (assumed WGS84 unless the record states otherwise, convention C5); the value must match the field regex (at most 8 decimals; one of the missing sentinels is not a valid source form); more than 8 decimals or a non-WGS84 datum → no value, the submitter supplies it (never truncated). |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: locationOfOrigin; only when the value is a GeoCoordinates; path GeoCoordinates.longitude; → decimal degrees, WGS84 (assumed, convention C5); regex check (at most 8 decimals); out of range or non-WGS84 → no value, the submitter supplies it (never truncated). |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (exactMatch, conditional) | locationOfOrigin: locationOfOrigin (GeoCoordinates\|Place\|Text); only the Text/Place name of the origin; Place → its name (place name or street address), no name → no value; → 'region name followed by locality name' (join region and locality with ', ' if the source gives both); GeoCoordinates-only values feed the lat/lon rows instead. Conflict between the text and coordinate rows (they disagree on where) → the submitter says. |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text/URL/DefinedTerm); take the label of the habitat category (ENVO term or free text); URL without a retrievable label → no value, the submitter says; several values → the one describing the sampled habitat, else the submitter chooses. |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: Sex.value (Text/URL/DefinedTerm; an object is written as its label); Text → copy to the sex attribute. Validates against the free-text attribute; a value that is a URL or a term whose label is empty → no value, the submitter says. |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: locationOfOrigin; the country or sea name component of the origin, taken from the Text/Place name or, for a GeoCoordinates, only when the record or the submitter states the country/sea (coordinates alone do not establish it; a gazetteer lookup is not part of the main path → if the country cannot be stated, the submitter supplies the field); → must be one of the INSDC country/sea names (294 allowed values), else no value and the submitter supplies the field (never the closest name). |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: collector; only when the value is an Organization (a Person value feeds collected_by and never comes here); the organization's name; → 'Institute Name, Institute Address' — the address is not in the source, so the name-only form is submitted and the submitter completes the address (flagged, not silent); several collectors → the institution of the one who did the collecting, else the submitter chooses. |
| specimen_voucher | recommended | **external** | — | Voucher identifier of the physical specimen that remains. No source property; a typed value in additionalProperty is not asserted. The submitter supplies it. |

### Source properties without a target in `ERC000053:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (25): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 8, direct 1, external 20

## Worked example

See `worked_example.md` (next to this report).
