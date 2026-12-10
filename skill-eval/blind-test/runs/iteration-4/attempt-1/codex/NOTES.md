# Decisions and open items

## Calls made by Codex

- I treated the target scope as ERC000053 only, because the brief explicitly names that field list. The supplied XSD locates ENA sample-object fields mentioned in no-match comments and examples.
- I took the pinned BioSample HTML as the complete property roster and used JSON-LD declarations for identifiers and range evidence where available. The inventory preserves the discrepancies and the built comments flag them.
- I used XML NAME for project-minted `ERC000053:` identifier suffixes and XML LABEL for ENA attribute tags. Both the field namespace and the mapping set IRI are provisional. I used an HTTPS mapping set IRI because the bundled validator rejected the initial URN form. Version 0.1.0 identifies both the draft set and protocol.
- I chose CC BY-SA 4.0 as the draft crosswalk licence, consistent with the notice on the supplied BioSample page, and deferred owner ratification and release. I recorded the licences explicitly shown in supplied sources. The two JSON-LD files, ENA XML and SSSOM schema have source-licence TODOs because they contain no licence notice. The crosswalk licence applies to the crosswalk. The source manifest records the separate source terms.
- I used the pinned bundle for prior-art assessment. It contains no reusable crosswalk, and availability elsewhere remains unknown.
- I chose the collection and endpoint evidence rules, exact allowed-value checks, identifier keys and issuer checks, and precedence or pooling for multiple candidates as documented in [conventions](protocol/conventions.md). For generic links I require independent evidence of the actual relationship before conversion. I used the rubric’s evidence bands to choose each base confidence. The owner’s 0.75 weighting is applied only by the builder, using its three-decimal half-up rounding.
- I left five fields external after considering source candidates. They require a barcoding center, the expert who identified the specimen and that expert’s institutional affiliation, a genome acquisition lab, or depth below the local surface. The coverage report lists the evidence missing for each.
- I recorded local handoff and deferred hosting, maintenance, feedback arrangements, attribution and the review decision. The owner can supply the human participant name, institution and ORCID. Human author and reviewer metadata remain pending. Elapsed curation time was not instrumented.
- PyYAML was available. sssom-py was unavailable, so I used the shipped schema-driven validator under the offline brief. It reports zero errors and three warnings for the creator TODO and missing author/reviewer provenance.

## Skill and source ambiguities

- The skill defaults to a second sample-object set only for unbounded target scope. I used one set for the checklist scope in this brief. I kept the procedural review fields deferred under the brief’s explicit instruction that no independent reviewer is available.
- ERC000053 date descriptions show a colon-bearing UTC offset that the pinned regex rejects. Use a lossless UTC representation when possible and retain the original value for review otherwise. Coordinates use an unescaped dot in the regex and need numeric validation before matching. The depth description allows intervals while its regex accepts scalar numbers and missing tokens. That discrepancy remains visible in the external depth row.
- The coverage script summarizes optional fields by count. I added a row-level optional table from the same curation so every target can be audited in the report.
- The source manifest keeps the filenames and URLs supplied in SOURCES.tsv, including the JSON-LD files supplied under local names that differ from their URL basenames.
