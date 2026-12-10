# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA sample checklist ERC000053 (Tree of Life)

File: `bioschemas-biosample-0.2_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 92 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:narrowMatch` 38

No-match rows: 39 unmapped source properties, 7 target fields without a source.

Target status counts: conditional 32, direct 1, external 7, lookup 2

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional), sampleType (narrowMatch, conditional) | anatomicalStructure: anatomicalStructure → text ; AnatomicalStructure/DefinedTerm → its name; URL → the label of the term ; precedence 1 of 3 (before anatomicalSystem, sampleType) / anatomicalSystem: anatomicalSystem → text ; AnatomicalSystem/DefinedTerm → its name; URL → the label of the term ; precedence 2 of 3 (only when anatomicalStructure is absent) / sampleType: sampleType → text ; selector: only a value that names an anatomical part or substance of the organism (a DefinedTerm from UBERON, a published namespace, or confirmed by the submitter) ; precedence 3 of 3 |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage → one of the 23 lifestage values ; Text/DefinedTerm name → matching list value; QuantitativeValue (an age) → the age class only when the submitter states it |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (narrowMatch, conditional) | project: project → ResearchProject.name ; precedence 1 of 2 (before studyTitle) / studyTitle: studyTitle → text ; selector: only when the submitter confirms that the study is the project within which the sequencing was organized ; precedence 2 of 2 (only when project has no name) |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector → name ; Person/Organization → its name ; joint partner of the collecting_institution row (one agent per role) |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional), dateCreated (narrowMatch, conditional) | dateCollected: dateCollected → ISO 8601 text ; Event routing: the ordinary field, unless the record or the submitter shows the value belongs to an earlier collection of a zoo/botanic-garden/culture-collection specimen (then the original_* row) ; precedence 1 of 2 (before dateCreated) / dateCreated: dateCreated → ISO 8601 text ; selector: only when the submitter confirms that the creation of the sample was its collection (not a preparation step and not the record being added to a feed) ; precedence 2 of 2 (only when dateCollected is absent) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → latitude in decimal degrees ; GeoCoordinates.latitude, Place.geo(GeoCoordinates).latitude or Place.latitude; Text and GeoShape give none ; joint with the geographic_location_longitude row (same point; pairing from the target) ; Event routing: the ordinary field, unless the record or the submitter shows the value belongs to an earlier collection of a zoo/botanic-garden/culture-collection specimen (then the original_* row) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → longitude in decimal degrees ; GeoCoordinates.longitude, Place.geo(GeoCoordinates).longitude or Place.longitude ; joint with the geographic_location_latitude row (same point; pairing from the target) ; Event routing: the ordinary field, unless the record or the submitter shows the value belongs to an earlier collection of a zoo/botanic-garden/culture-collection specimen (then the original_* row) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address(PostalAddress).addressRegion and addressLocality, written region then locality ; a Text locationOfOrigin only when the submitter confirms it names a region and locality ; Event routing: the ordinary field, unless the record or the submitter shows the value belongs to an earlier collection of a zoo/botanic-garden/culture-collection specimen (then the original_* row) |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem → text ; Text as is; DefinedTerm → its name; URL (e.g. an ENVO IRI) → the term label |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex → text ; Text as is; DefinedTerm → its name; URL → the label of the term it names |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin → Place.address(PostalAddress).addressCountry, or Place.geo(GeoCoordinates).addressCountry ; ISO 3166 code or Country name → the INSDC country-list name through the INSDC list ; Event routing: the ordinary field, unless the record or the submitter shows the value belongs to an earlier collection of a zoo/botanic-garden/culture-collection specimen (then the original_* row) |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional, joint) | collector: collector → 'Institute Name, Institute Address' ; Person.affiliation(Organization).name + address; an Organization collector → its own name + address ; joint with the collected_by row (same agent; pairing from the target, which ties the institution to the person collecting) |
| specimen_voucher | recommended | **external** | — | Identifier of the voucher specimen remaining after sequencing, a related object. Candidate: a linked Sample's identifier in INSDC institution_code:collection_code:voucher_id form, but the source has no property naming the voucher relation and no typed carrier; not asserted (no role is invented). Value from the submitter / the collection. |

### Source properties without a target in `enachecklist:ERC000053`

- **BioSample** (2): scientificName, associatedPhenotype
- **BioChemEntity** (5): taxonomicRange, associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation
- **Sample** (23): additionalProperty, keywords, datePublished, dateModified, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 21, direct 1, external 6, lookup 1

## Worked example

See `worked_example.md` (next to this report).
