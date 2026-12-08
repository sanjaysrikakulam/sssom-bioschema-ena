# Writes curation.main.tsv from the list below (keeps tabs out of hand-edited text). Run: python3 -I make_curation.py
B="bioschemastypesdrafts:"; H="bioschemastypesdraftshttp:"; E="ERC000011:"; N="sssom:NoTermFound"
R=[]
def pos(s,p,o,c,d,comb,vt,cm): R.append([s,p,o,c,d,comb,vt,cm])
def nm(s,cm): R.append([s,"skos:exactMatch",N,"","no-match","","",cm])
def ext(o,cm,d="external"): R.append([N,"skos:exactMatch",o,"",d,"","",cm])

pos(B+"sex","skos:closeMatch",E+"sex","0.9","direct","alone",
 "Text -> copy || DefinedTerm -> DefinedTerm.name (keep termCode only in a comment, ENA field is free text) || URL -> no value unless a label can be resolved (then review)",
 "Same referent and entity: BioSchemas 'biological sex of the individual from which the sample was obtained' vs ENA 'sex of the organism from which the sample was obtained'. closeMatch, not exact, because DefinedTerm/URL values need object -> name conversion; ENA field is a free TEXT_FIELD so no vocabulary conflict.")
pos(B+"developmentalStage","skos:closeMatch",E+"dev_stage","0.8","conditional","alone",
 "Text -> copy || DefinedTerm -> DefinedTerm.name || QuantitativeValue (an age, e.g. 3 years) -> no value: ERC000011 has no age field, flag for submitter",
 "Both describe the developmental stage of the source organism at sampling: BioSchemas 'temporal subdivision of a developmental process ... age or stage of the object when the sample was created' vs ENA 'obtained from an organism in a specific developmental stage'. Caveat: the source range admits an age (QuantitativeValue), which is not a stage, hence condition and 0.8.")
pos(B+"anatomicalStructure","skos:narrowMatch",E+"tissue_type","0.6","conditional","alone",
 "Only when the value names a tissue (or the submitter accepts an organ name as tissue type) || AnatomicalStructure -> AnatomicalStructure.name; DefinedTerm -> DefinedTerm.name; URL (e.g. UBERON IRI) -> label lookup then review || organ-level values -> review",
 "BioSchemas 'organ or tissues the sample was collected from' is broader than ENA 'tissue type from which the sample was obtained' (tissue only); the target is the narrower concept. ERC000011 has no organism part field, so tissue_type is the closest field; 0.6 because organ values only fit by convention. cell_type and tissue_lib rejected (cell vs anatomical structure; library, not structure).")
pos(H+"dateCollected","skos:narrowMatch",E+"collection_date","0.8","conditional","alone",
 "Only when dateCollected is the collection of the submitted material (not an earlier wild-origin collection of an ex-situ specimen) || Date -> copy (YYYY, YYYY-MM or YYYY-MM-DD) || DateTime -> convert to UTC and write YYYY-MM-DDThh:mm[:ss]Z (the ENA regex accepts only Z or +-hh offsets, not +hh:mm) || validate against the ERC000011 collection date regex || absent or ex-situ -> no value; submitter supplies a date or an INSDC missing-value term (e.g. 'not collected', 'missing')",
 "Event qualifier: BioSchemas 'date on which the sample was collected' vs ENA 'date the sample was collected with the intention of sequencing'. The ENA concept is narrower (one particular collection event), so narrowMatch with a condition, not exactMatch. Value types agree (ISO 8601 date/datetime, right-truncation allowed). ERC000011 has no original_collection_date for ex-situ material.")
pos(H+"collector","skos:closeMatch",E+"collected_by","0.8","conditional","alone",
 "Only when collector collected the submitted material (for an ex-situ specimen the original wild collector is not the ENA collected_by; leave empty and let the submitter supply) || Person -> Person.name, else givenName + ' ' + familyName || Organization -> Organization.name || several collectors -> join names with ', ' (single-valued field) || Text (non-conformant markup) -> copy",
 "Same role: BioSchemas 'Person or Organization who collected the Sample' vs ENA 'name of persons or institute who collected the specimen'. closeMatch because the source value is an object and the target wants a name string; entity differs slightly (sample vs specimen) and the same event condition as dateCollected applies, hence 0.8.")
pos(H+"locationOfOrigin","skos:relatedMatch",E+"geographic_location_country_andor_sea","0.6","conditional","alone",
 "Only when locationOfOrigin is where the submitted material was collected || Place.address.addressCountry (Country.name or ISO 3166 code) -> INSDC country list name (validate against the 294 allowed values) || GeoCoordinates.addressCountry -> same || Text or Place without country -> reverse geocoding/manual review, else no value; submitter supplies country or a missing-value term",
 "Country is one component of the location value, extracted by path, so relatedMatch (component extraction), not a hierarchy predicate. Event qualifier: BioSchemas 'location from which the sample was originally collected' vs ENA 'where the sample was collected from, with the intention of sequencing'. 0.6 because country is often absent from the source and needs list conversion.")
pos(H+"locationOfOrigin","skos:relatedMatch",E+"lat_lon","0.75","conditional","alone",
 "Only when the value is GeoCoordinates or a Place with geo GeoCoordinates || latitude, longitude -> decimal degrees WGS84 formatted 'd.dddd N|S d.dddd E|W' (INSDC lat_lon format) || GeoShape, Text or Place without geo -> no value",
 "Coordinates are one component of the location value (GeoCoordinates.latitude/longitude), so relatedMatch with an extraction path. ENA 'geographical coordinates of the location where the specimen was collected'. Same event condition as the country row. 0.75: well-defined path, but present only for GeoCoordinates values.")
pos(H+"locationOfOrigin","skos:relatedMatch",E+"geographic_location_region_and_locality","0.6","conditional","alone",
 "Only when locationOfOrigin is a Place with address or name, or Text || Place.address.addressRegion + ', ' + addressLocality, else Place.name || Text -> copy after removing the country name || GeoCoordinates only -> no value",
 "Region and locality are components of the location value; ENA 'region name followed by the locality name'. relatedMatch with extraction path; 0.6 because free-text locations do not separate region and locality reliably.")
pos(H+"environmentalSystem","skos:broadMatch",E+"isolation_source","0.75","conditional","alone",
 "Text -> copy || DefinedTerm -> DefinedTerm.name, optionally followed by ' [' + termCode + ']' (e.g. ENVO id) || URL -> label lookup then review",
 "BioSchemas 'habitat that describes elements of an ecosystem where the sample was collected' is covered by ENA 'physical, environmental and/or local geographical source of the biological sample', which is broader (also physical and geographic sources); target is the broader concept, so broadMatch. environmental_sample rejected: it is a yes/no flag for bulk environmental DNA, not a habitat.")

nm(B+"scientificName","No ERC000011 field holds the organism's scientific name: in ENA it is a core sample field (SAMPLE_NAME/SCIENTIFIC_NAME, with mandatory TAXON_ID looked up from the NCBI taxonomy), outside the checklist. Belongs in a separate core-fields set (not built: ENA sample XSD not pinned). Rejected candidates: host scientific name (a different organism, the host), sub_species/variety/strain (infraspecific names; the source definition lists order..specific epithet only).")
nm("schema:identifier","Generic identifier ('any kind of identifier for any kind of Thing'). Typed ENA fields specimen_voucher, bio_material and culture_collection require INSDC institution:collection:id triples; BioSchemas defines no propertyID convention that marks such a value, so no mapping is asserted (see the external rows for those fields). Natural home is the ENA core sample alias or an external identifier in the core set (not built).")
nm("schema:name","Free display name of the item. No ERC000011 field takes a sample name; in ENA it maps to core sample fields (TITLE or alias), outside the checklist, to be handled in the core-fields set (not built). isolate/strain rejected: they name the source organism population, not the sample.")

X={
"cell_type":"Not covered by the 10 in-scope properties; anatomicalStructure names organs/tissues, not cell types. Submitter supplies (cell type from which the sample was obtained).",
"germline":"Yes/no statement about somatic rearrangement; no in-scope property carries it. Submitter supplies.",
"tissue_lib":"Tissue library is a lab artefact, not described by any in-scope property. Submitter supplies.",
"identified_by":"Name of the taxonomic identifier (expert); no in-scope property records who identified the organism. Submitter supplies.",
"environmental_sample":"Flag for bulk environmental DNA without reliable organism identification; environmentalSystem describes habitat, not this. Submitter supplies.",
"mating_type":"No in-scope property; sex is a different concept (sexually dimorphic organisms). Submitter supplies.",
"lab_host":"Laboratory host organism; not represented by the in-scope properties. Submitter supplies.",
"host_scientific_name":"Natural host organism; scientificName is the sampled organism itself, not its host. Submitter supplies.",
"bio_material":"Candidate source: schema:identifier, but only if a value is known to be an INSDC biomaterial triple (institution:collection:id); BioSchemas has no propertyID convention for that, so none is asserted. Submitter supplies.",
"culture_collection":"Candidate source: schema:identifier, only if known to be an INSDC culture collection id; no convention defined. Submitter supplies.",
"specimen_voucher":"Candidate source: schema:identifier, only if known to be an INSDC specimen voucher triple; no convention defined. Submitter supplies.",
"cultivar":"Infraspecific information not in the in-scope properties (scientificName covers order..specific epithet). Submitter supplies.",
"ecotype":"Infraspecific information not in the in-scope properties. Submitter supplies.",
"isolate":"No in-scope property names the source isolate (name is the sample's own name). Submitter supplies.",
"sub_species":"Not in the in-scope properties; parsing a trinomial out of scientificName is not asserted (source definition stops at specific epithet). Submitter supplies.",
"variety":"Infraspecific rank not in the in-scope properties. Submitter supplies.",
"sub_strain":"Not in the in-scope properties. Submitter supplies.",
"cell_line":"Not in the in-scope properties. Submitter supplies.",
"serotype":"Not in the in-scope properties. Submitter supplies.",
"serovar":"Not in the in-scope properties. Submitter supplies.",
"strain":"Not in the in-scope properties. Submitter supplies.",
}
for k,v in X.items(): ext(E+k,v)

cols=["subject_id","predicate_id","object_id","base_confidence","disposition","combination","value_transformation","comment"]
with open("curation.main.tsv","w",encoding="utf-8",newline="") as f:
    f.write("\t".join(cols)+"\n")
    for r in R:
        assert all("\t" not in c and "\n" not in c for c in r)
        f.write("\t".join(r)+"\n")
print(len(R),"rows")
