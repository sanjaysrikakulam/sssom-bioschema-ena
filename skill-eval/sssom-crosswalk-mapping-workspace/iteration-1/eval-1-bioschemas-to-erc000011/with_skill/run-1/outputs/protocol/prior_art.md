# Prior art (checked 2026-12-08, offline)

No network was available during this run, so no fresh search of mapping repositories was possible. What is known:

| Candidate | Why it does not fit |
|---|---|
| BioSchemas BioSample/Sample type pages | Some property descriptions mention ENA/BioSamples, but they give no property-level, machine-readable crosswalk to ERC000011 field names with predicates and conditions. |
| ENA / BioSamples JSON attribute conventions | BioSamples stores ENA checklist attributes as free key/value `characteristics`; that is a storage convention, not a mapping from BioSchemas properties. |
| GBH2026 crosswalks for other ENA checklists (e.g. ERC000053 Tree of Life) | Different target checklist (different fields, e.g. `organism part`, `lifestage`, `original_*` fields that ERC000011 lacks). Not reused here; this set was curated from the pinned sources only. |

To do before publishing: search mapping-commons / SSSOM registries and BioHackathon outputs for an existing
BioSchemas -> ENA sample crosswalk and record the result here (Pre-mapping C4 is answered "unknown" until then).
