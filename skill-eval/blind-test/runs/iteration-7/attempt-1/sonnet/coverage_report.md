# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 90 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 6, `skos:narrowMatch` 29, `skos:relatedMatch` 1

No-match rows: 41 unmapped source properties, 10 target fields without a source.

Target status counts: conditional 30, direct 2, external 10

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: BioSample.anatomicalStructure → name of the AnatomicalStructure/DefinedTerm ; precedence: first; anatomicalSystem is used only when no structure is given / anatomicalSystem: BioSample.anatomicalSystem → name of the AnatomicalSystem/DefinedTerm ; precedence: second, only when anatomicalStructure is absent |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: BioSample.developmentalStage → name/text, matched to the 23 allowed lifestage values ; submitter or review chooses when no match; QuantitativeValue (an age) does not map |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (relatedMatch, conditional) | project: Sample.project (ResearchProject) → its name ; precedence: first; studyTitle is the fallback / studyTitle: Sample.studyTitle → text ; precedence: second, used only when project has no name and the submitter confirms the study is the sequencing project |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Sample.collector (Person\|Organization) → name |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: Sample.dateCollected → ISO 8601 text ; precedence: ordinary field by default; event routing to original_collection_date see that row |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: Sample.locationOfOrigin → GeoCoordinates.latitude, or Place.geo(GeoCoordinates).latitude ; decimal degrees WGS84 ; joint with the longitude row (both from one GeoCoordinates, or neither) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: Sample.locationOfOrigin → GeoCoordinates.longitude, or Place.geo(GeoCoordinates).longitude ; decimal degrees WGS84 ; joint with the latitude row |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Sample.locationOfOrigin → Place.address(PostalAddress).addressRegion + addressLocality, joined as "region, locality" ; Text value used as it is when no structured address |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Sample.environmentalSystem → text (DefinedTerm → name; URL → ENVO label via vocabulary) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: BioSample.sex → text ; DefinedTerm → its name; URL → label needs the vocabulary (submitter/review) |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Sample.locationOfOrigin → Place.address.addressCountry (Country.name or Text), or GeoCoordinates.addressCountry ; name must be one of the 294 INSDC countries/seas; submitter or review otherwise |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: Sample.collector → Person.affiliation → Organization.name (collector is a Person) ; else Sample.collector → Organization.name (collector is itself an Organization) ; condition: the record or submitter confirms the institution is the collector's institution |
| specimen_voucher | recommended | **external** | — | Identifier of the physical specimen remaining after sequencing, not this sample record; the collection/submitter supplies it. |

### Source properties without a target in `ENA:ERC000053`

- **BioSample** (3): scientificName, cellType, associatedPhenotype
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (24): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 19, direct 1, external 9

## Worked example

See `worked_example.md` (next to this report).
