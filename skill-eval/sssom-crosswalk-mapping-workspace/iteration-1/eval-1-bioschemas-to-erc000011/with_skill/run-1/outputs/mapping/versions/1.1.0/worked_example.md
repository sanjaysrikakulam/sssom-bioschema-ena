# Worked example (set 1.1.0; unchanged from 1.0.0 except that collected_by now states the event condition)

Records are invented for illustration. Markup uses `"@context": "https://schema.org"`, so every key expands to
`http://schema.org/<name>`; the converter joins keys to subject IDs through the inventory's `markup_iri` column.

## A. Record that yields both mandatory fields

```json
{"@context": "https://schema.org", "@type": "BioSample",
 "name": "Red fox RF-12, liver", "identifier": "RF-12-L1", "scientificName": "Vulpes vulpes",
 "sex": "female", "developmentalStage": "adult",
 "anatomicalStructure": {"@type": "DefinedTerm", "name": "liver", "termCode": "UBERON:0002107"},
 "dateCollected": "2025-06-14T09:30:00+02:00",
 "collector": {"@type": "Person", "givenName": "Ana", "familyName": "Silva"},
 "locationOfOrigin": {"@type": "Place", "name": "Hainich National Park",
   "address": {"@type": "PostalAddress", "addressCountry": "DE", "addressRegion": "Thuringia", "addressLocality": "Hainich"},
   "geo": {"@type": "GeoCoordinates", "latitude": 51.0798, "longitude": 10.4351}},
 "environmentalSystem": "temperate broadleaf forest"}
```
The sample was taken in the field for sequencing, so the event conditions hold.

| ENA tag | Value | Row (subject -> predicate) | Note |
|---|---|---|---|
| collection date (M) | `2025-06-14T07:30Z` | dateCollected -> narrowMatch | DateTime converted to UTC; `+02:00` would fail the ENA regex |
| geographic location (country and/or sea) (M) | `Germany` | locationOfOrigin -> relatedMatch | `DE` -> INSDC country list name |
| geographic location (region and locality) | `Thuringia, Hainich` | locationOfOrigin -> relatedMatch | addressRegion + addressLocality |
| lat_lon | `51.0798 N 10.4351 E` | locationOfOrigin -> relatedMatch | from Place.geo |
| collected_by | `Ana Silva` | collector -> closeMatch | givenName + familyName |
| sex | `female` | sex -> closeMatch | Text copied |
| dev_stage | `adult` | developmentalStage -> closeMatch | Text copied |
| tissue_type | `liver` | anatomicalStructure -> narrowMatch | organ-level value: flagged for review by the condition |
| isolation_source | `temperate broadleaf forest` | environmentalSystem -> broadMatch | Text copied |

Not filled from this record: scientificName, name, identifier (no ERC000011 field; ENA core fields SCIENTIFIC_NAME/
TAXON_ID, TITLE, alias belong in a core set that is not built), and the 21 `external` fields (e.g. specimen_voucher,
even if `RF-12-L1` were a voucher: no convention says so). The submission passes the checklist's two mandatory fields;
ENA still needs the core TAXON_ID (look up Vulpes vulpes in NCBI Taxonomy) from outside this set.

## B. Failing record (ex-situ specimen)

```json
{"@context": "https://schema.org", "@type": "BioSample",
 "name": "Andean bear blood, zoo", "scientificName": "Tremarctos ornatus",
 "dateCollected": "1998-05", "locationOfOrigin": "Andes, wild-caught",
 "collector": {"@type": "Organization", "name": "Example Zoo"}}
```
The blood was drawn in a zoo in 2024; `dateCollected` and `locationOfOrigin` describe the wild origin of the animal.

| ENA tag | Result | Why |
|---|---|---|
| collection date (M) | **no value** | Condition fails: dateCollected is the original wild collection, not the collection of the submitted material; ERC000011 has no original_collection_date. Submitter must supply 2024 sampling date or a missing-value term |
| geographic location (country and/or sea) (M) | **no value** | Condition fails (origin, not sampling location) and the Text value has no country; submitter supplies |
| lat_lon, region and locality | no value | Text value, no GeoCoordinates |
| collected_by | `Example Zoo` only if the zoo drew the sample | same event condition |

ENA would reject this record for the two missing mandatory fields until the submitter adds them.
