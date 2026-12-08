# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA Tree of Life sample checklist (ERC000053)

File: `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` · version 1.1.0 · 94 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 4, `skos:narrowMatch` 2, `skos:relatedMatch` 32

No-match rows: 40 unmapped source properties, 15 target fields without a source.

Target status counts: conditional 27, external 15

### Mandatory and recommended target fields

| Field (ENA tag) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalSystem (relatedMatch, conditional), anatomicalStructure (broadMatch, conditional), sampleType (relatedMatch, conditional) | anatomicalSystem: Only when the record documents the anatomical system itself as the sampled part (a missing organ label is not enough) ; AnatomicalSystem/DefinedTerm -> name; URL -> UBERON label ; one value; flag disagreement with anatomicalStructure/sampleType / anatomicalStructure: AnatomicalStructure/DefinedTerm -> name (keep termCode/URL for traceability); URL -> UBERON label; Text is not in the JSON-LD range and is accepted only as compatibility input ; exclude cell-level values (ENA organism part excludes cells) ; one value; flag disagreement with anatomicalSystem/sampleType / sampleType: Only when the value identifies the sampled anatomical part or the whole organism (ToL convention value 'WHOLE ORGANISM') ; values such as 'DNA extract' or 'environmental sample' do not apply ; one value; flag disagreement with the anatomy rows |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Only the stage of the source organism at collection ; DefinedTerm/Text -> one of the 23 ERC000053 lifestage values ; QuantitativeValue (age) -> stage only with a documented species-specific rule |
| project name | mandatory | **conditional** | project (relatedMatch, conditional), studyTitle (relatedMatch, conditional), studyID (relatedMatch, lookup) | project: ResearchProject.name of the project within which the sequencing is organised (e.g. 'DToL'), verified by the submitter ; several verified projects -> one value each (field is multiple) ; flag conflicting candidates / studyTitle: Only when project is absent and the study title is confirmed as the sequencing project's name / studyID: Recognised ENA/INSDC study or project accession (PRJEB..., ERP...) -> resolve via the ENA portal to the project name ; the submitter verifies it is the sequencing project |
| collected_by | mandatory | **conditional** | collector (closeMatch, conditional) | collector: Person -> name (or givenName familyName); Organization -> name; several collectors -> names joined with ', ' (identifiers are lost) ; Text is outside the declared range; accept only as compatibility input |
| collection date | mandatory | **conditional** | dateCollected (narrowMatch, conditional) | dateCollected: Only when the date refers to the collection of the material being submitted (not an ex-situ origin) ; ISO 8601, keep the given precision (YYYY, YYYY-MM, YYYY-MM-DD, date-time) ; normalise time-zone offsets to Z where possible and validate against the ERC000053 regex; route failures to review |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only when the location describes the collection of the material being submitted (not the origin of an ex-situ specimen from a zoo, garden or culture collection) ; GeoCoordinates.latitude or Place.geo.latitude -> decimal degrees WGS84, within -90..90, max 8 decimals ; Text or Place without geo -> no value ; latitude and longitude from the same point |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only when the location describes the collection of the material being submitted (not the origin of an ex-situ specimen from a zoo, garden or culture collection) ; GeoCoordinates.longitude or Place.geo.longitude -> decimal degrees WGS84, within -180..180, max 8 decimals ; Text or Place without geo -> no value ; latitude and longitude from the same point |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only when the location describes the collection of the material being submitted (not the origin of an ex-situ specimen from a zoo, garden or culture collection) ; both parts needed: Place.address.addressRegion + addressLocality, or verified text naming region and locality ; a bare Place.name or GeoCoordinates only -> lookup (gazetteer) or submitter input |
| habitat | mandatory | **conditional** | environmentalSystem (closeMatch, conditional) | environmentalSystem: Only for the same collection site ; DefinedTerm/URL -> verified ENVO label (keep the id if the submission tool supports it); Text -> as is ; one description; flag conflicts |
| sex | mandatory | **conditional** | sex (closeMatch, conditional) | sex: Text -> as is when unambiguous; DefinedTerm -> name; URL -> term label (e.g. PATO) ; one value; flag conflicting values |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only when the location describes the collection of the material being submitted (not the origin of an ex-situ specimen from a zoo, garden or culture collection) ; Place.address.addressCountry or GeoCoordinates.addressCountry (Country.name or Text) -> one of the 294 INSDC country/sea values ; coordinates only -> reverse geocoding (lookup) ; unparseable text -> submitter input |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Only an affiliation attributable to the collection (Person.affiliation, or an Organization stated to be the collecting institution) ; serialise 'Institute Name, Institute Address' from Organization.name and PostalAddress/Text address ; several affiliations -> review; none -> submitter supplies |
| specimen_voucher | recommended | **conditional** | alternateIdentifier (relatedMatch, conditional), identifier (relatedMatch, conditional) | alternateIdentifier: Only a PropertyValue whose propertyID names the identifier type ('specimen_voucher') and whose value identifies the physical specimen kept after sequencing; untyped values cannot be routed ; format institution_code:collection_code:voucher_id with INSDC biocollections codes / identifier: Only a PropertyValue whose propertyID names the identifier type ('specimen_voucher') and whose value identifies the physical specimen kept after sequencing; untyped values cannot be routed ; format institution_code:collection_code:voucher_id with INSDC biocollections codes |

### Source properties without an ERC000053 target

- **BioSample** (2): scientificName, associatedPhenotype
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (24): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 14, external 15

## BioSchemas BioSample (0.2-DRAFT) to ENA sample object core fields (SRA.sample.xsd) - supplement to the ERC000053 set

File: `mapping/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv` · version 1.1.0 · 9 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 3, `skos:relatedMatch` 5

No-match rows: 0 unmapped source properties, 0 target fields without a source.

Target status counts: conditional 3, direct 1, lookup 2

### Target fields

| Field (ENA tag) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| TAXON_ID | mandatory | **lookup** | scientificName (relatedMatch, lookup), taxonomicRange (relatedMatch, lookup) | scientificName: DefinedTerm/TaxonName with an identifier in the NCBITaxon namespace (verify the namespace) -> numeric id ; Text, DefinedTerm.name or TaxonName.name -> NCBI Taxonomy lookup (ENA taxonomy service) ; verify that the taxon is the sample's source organism; ambiguous, unregistered or conflicting values -> review / taxonomicRange: Only if scientificName is absent ; Taxon/DefinedTerm with an NCBITaxon identifier -> numeric id; Text -> lookup ; verify that the taxon is the sample's source organism; ambiguous, unregistered or conflicting values -> review (taxonomicRange may name a broader or merely related taxon) |
| SCIENTIFIC_NAME | optional | **conditional** | scientificName (closeMatch, conditional) | scientificName: Text, DefinedTerm.name or TaxonName.name -> the name registered in INSDC Taxonomy (or accepted synonym) for the same resolved TAXON_ID ; keep informative ranks and qualifiers; drop higher-rank prefixes only when they are not part of the registered name |
| COMMON_NAME | optional | **lookup** | scientificName (relatedMatch, lookup) | scientificName: Resolve TAXON_ID as above, then take the GenBank common name of that taxon from NCBI Taxonomy ; no GenBank common name -> omit (optional field) |
| TITLE | optional | **conditional** | name (closeMatch, conditional) | name: Text -> as is; several names or languages -> pick one by a documented preference (e.g. English, shortest descriptive) |
| DESCRIPTION | optional | **direct** | description (closeMatch, direct), disambiguatingDescription (broadMatch, conditional) |  |
| alias | optional | **conditional** | identifier (relatedMatch, conditional), alternateIdentifier (relatedMatch, conditional) | identifier: Only the submitter's own local identifier (Text, or PropertyValue.value) that is unique within the Webin account; not accessions or URLs issued by other databases ; conflicting local ids -> review / alternateIdentifier: Only if identifier does not qualify; same conditions as for identifier |

## Worked example

See `mapping/worked_example.md`.
