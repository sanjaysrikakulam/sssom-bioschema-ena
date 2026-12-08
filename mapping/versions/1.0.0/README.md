# Snapshot 1.0.0 (archived as made; not edited)

Known defect found by review 01 (finding 17): the configs here keep the live relative paths
(`../sources/...`, `../inventory/...`), so they do not resolve from this directory. The copied inventories in
`inventory/` and `sources/` at the project root are the inputs that were used. From 1.1.0 on, snapshots are
written by `scripts/snapshot.py`, which rewrites config paths so that each snapshot rebuilds by itself.
