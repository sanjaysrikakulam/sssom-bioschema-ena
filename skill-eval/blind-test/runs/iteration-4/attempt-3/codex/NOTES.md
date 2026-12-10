# Notes on the draft

## Calls made for this run

- Kept the owner's checklist boundary and built one set. The ENA sample XSDs are pinned as context for taxonomy and other fields maintained in the sample object.
- Used a provisional HTTPS mapping set ID and versions 0.1.0 for the mapping and protocol. Used pinned XML NAME keys as minted target CURIEs, XML LABEL as the submission tag and the pinned type page as the source roster.
- Proposed CC BY 4.0 for the original mapping contributions. The owner confirms the release terms if the draft is published. The BioSample page states CC BY-SA 4.0 and the two XSDs state Apache-2.0. The source manifest leaves explicit licence TODOs for the two JSON-LD files, the checklist XML and the SSSOM schema, whose terms were unverified offline.
- Recorded prior-art status as unknown beyond the supplied offline files. Kept the deliverable local and deferred public hosting, publication details, feedback mechanism and maintenance commitment to the owner.
- Used the bundled validator because the reference sssom-py command was unavailable under the offline workflow. Recorded review as pending, provisional (0 of 2), with no assessor IDs or review outcomes. Participant name and ORCID/ROR, human curator and reviewer metadata remain open.
- Specified how to check collection events, choice lists, coordinates, dates, roles, related specimens and typed identifiers, including when to require registry verification and how to handle conflicting values. The conventions and per-row decisions are in [protocol/conventions.md](protocol/conventions.md) and [mapping/curation.erc000053.tsv](mapping/curation.erc000053.tsv).
- Used conditional or lookup paths where a role, referent or event would need evidence. Those rows require actual record documentation, registry evidence or submitter confirmation before export. A generic extra property or a name match alone is insufficient. Depth stays external because the source site elevation measures from a different reference surface.

## Skill and input observations

- The bundled validator treats a UUID URN as a non-URI in `mapping_set_id`. Used an unregistered HTTPS ID under example.org for this draft.
- The supplied coverage generator summarizes optional field counts without listing individual optional fields for the main set. Added the individual optional statuses to the report using the same classification logic.
- The skill defaults to a rebuild snapshot with a flattened list of extra files. The snapshot includes the raw files and their manifest together, alongside the pinned builder inputs, scripts, workbook template and workflow evidence.
- The original ENA sample XSDs were pinned but used only for context. The skill's instruction to validate “both sets” applies when a second set is in scope. This brief calls for one checklist set.
- The pinned BioSchemas type page and JSON-LD use different namespaces and some different value ranges. The inventory preserves the source forms and the SSSOM builder records applicable identity and range notes.
- Some collection-date forms described by ERC000053 are rejected by its own regex. The mapping requires both calendar validity and a full regex match. The worked example uses a lossless UTC conversion. The depth description permits intervals, while the pinned regex only admits a scalar or a missing-data literal. Clarify the interval encoding with ENA if needed.
