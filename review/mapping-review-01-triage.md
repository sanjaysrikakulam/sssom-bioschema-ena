# Triage of mapping review 01 (Codex, gpt-6.2-sol, 2026-12-08) on mapping set 1.0.0 / protocol 1.0

Reviewer verdict: format conformant; weighting and cardinality correct; **route: major changes → back to pre-mapping**.
Decision: **route accepted.** Pre-mapping decisions were re-opened (protocol 1.1, see "Protocol changes" below),
then rows were re-mapped as mapping set **1.1.0**. Claims checked against the pinned sources before acceptance
(e.g. ENVO_00000111 label "forested area" confirmed via OLS; ENA original-location format and collection-date
wording confirmed in ENA_ERC000053.xml).

| # | Finding | Decision | Change in 1.1.0 |
|---|---|---|---|
| 1 | Taxonomy rows: TaxonName range, NCBITaxon namespace check, wrong-organism risk | Accepted (rules). **Predicate change for scientificName → SCIENTIFIC_NAME rejected**: both denote the organism's scientific name. The differences (ranks, registered synonym) are value conversion, which is closeMatch under our rubric. Base lowered to 0.80 | Rules handle DefinedTerm/TaxonName/Text, verify the NCBITaxon namespace and that the taxon is the sample's source organism, use the registered name for the resolved id |
| 2 | locationOfOrigin rows lack the collection-event guard; region needs both parts; elevation datum; original-location format | Accepted | Event guard on all five ordinary rows; region requires region+locality; elevation relative to mean sea level only; original location serialised "country \| … \| most specific" |
| 3 | dateCollected exactMatch overclaims; regex rejects some offsets; original collection date missed | Accepted | `narrowMatch` 0.80 conditional + regex validation; new row dateCollected → original_collection_date (relatedMatch 0.60, ex-situ only) |
| 4 | project is component extraction; studyID can be looked up | Accepted | project → relatedMatch 0.80; studyID → project_name relatedMatch 0.60 lookup (its no-match row removed) |
| 5 | collector rows | Accepted | collected_by base 0.85; institution only from an affiliation attributable to the collection; failing example uses a Person without affiliation |
| 6 | developmentalStage → lifestage should be relatedMatch; sex exactMatch overclaims | sex **accepted** (closeMatch 0.85). developmentalStage **predicate change rejected**: same referent (stage of the source organism); "when the sample was created" equals collection time for directly collected samples. This is now a stated condition. Base lowered to 0.80 | |
| 7 | organism-part rows: cells excluded, no automatic system substitution, Text not in JSON-LD range | Accepted | Rules updated |
| 8 | isPartOf/isRelatedTo/hasPart | Accepted, except typed derivation via isRelatedTo (no BioSchemas typing exists) | isPartOf → sample_derived_from needs a material-derivation link; new rows hasPart/isPartOf → relationship (0.55); hasPart no-match removed |
| 9 | Identifier rows | Accepted for typed `schema:identifier` (PropertyValue + propertyID is the common markup pattern) and the voucher format. **Rejected: identifier/url → sample_same_as.** A record whose own identifier is already an INSDC accession is already registered; equivalents are covered by sameAs/alternateIdentifier | New rows schema:identifier → tolid/specimen_id/gal_sample_id/specimen_voucher/bio_material (0.50); identifier no-match removed (it maps to alias in the core set); voucher/biomaterial format institution_code:collection_code:voucher_id |
| 10 | cellType, collectionMethod, habitat | Accepted. collectionMethod becomes **narrowMatch** 0.80 rather than the suggested relatedMatch: the source covers "conditions and methods", ENA only the method, so the target is narrower. Worked-example ENVO label fixed | |
| 11 | COMMON_NAME derivable by taxonomy lookup | Accepted | scientificName → COMMON_NAME relatedMatch 0.80 lookup; external row removed |
| 12 | External targets via role-typed links | Partly. Rows that would need **invented** role conventions (symbiont host link, proxy voucher/biomaterial, coordinator, identifier, GAL, barcoding centre) are rejected and stay `external`; their comments now name the candidate properties and say what evidence would be needed | Comments updated; maintainer comment fixed ("responsible for the sample") |
| 13 | Class-level scheme discrepancy; roster authority; markup join is a convention | Accepted | Set comment + sources/README; worked example pins the context and shows the join |
| 14 | curation_rule_text holds execution rules | Accepted | Transformation text moved to extension slot `value_transformation`; `disposition` and `combination` exported as extension slots; `comment` = rationale; coverage report shows full rules |
| 15 | Core positives | Accepted | name → TITLE conditional; description → DESCRIPTION closeMatch 0.85; new disambiguatingDescription → DESCRIPTION (broadMatch 0.75, alternative); new alternateIdentifier → alias (0.55, alternative) |
| 16 | Remaining no-matches fine; submitter comment wrong | Accepted | submitter comment fixed |
| 17 | Header provenance; licence scope; Sample dependency; broken archived config paths | Accepted. Version 1.0.0's snapshot is left as it was archived. A note in `versions/1.0.0/README.md` explains the broken paths, and new `snapshot.py` writes self-contained configs | mapping_tool states review status truthfully; licence scope sentence; subject_source_version names Sample 0.3-DRAFT |
| 18 | Worked example overstatements | Accepted | Fixed |

## Protocol changes (protocol 1.0 → 1.1; pre-mapping decisions re-opened, designer's calls while the user is away)
- P1 **Event semantics**: `dateCollected` and `locationOfOrigin` fill ENA's collection-event fields only when they
  describe the collection of the material being submitted. For ex-situ specimens (zoo, garden, culture collection),
  they fill the `original_*` fields instead, and only when the record says so.
- P2 **Evidence for identities**: taxon ids must come from NCBI Taxonomy (namespace verified); the sequencing
  project must be verified by the submitter; specimen/material identifiers require a typed PropertyValue
  (`propertyID` from a documented list) or external input.
- P3 **Row content**: `comment` = why the correspondence holds; `value_transformation` (extension) = how values move;
  `disposition`/`combination` exported as extensions.
- P4 **No invented conventions**: links that need role typing BioSchemas does not define stay `external`.
