# Exposure criteria for the new baseline (frozen 2026-12-09, before the skill and brief edits)

Reference F = `mapping/versions/1.6.0/` (protocol 1.7.0), and 1.6.1 (protocol 1.7.1, text-only fixes from review 10: the same 53 pairs and predicates, so the split and this list apply unchanged); split `split-1.6.0.tsv` (seed 20261209, 32 train / 21
held-out, sha256 8a722e34b3d4db852bc7868e1a7d759ad15c9b24491e7dc0e44bb0b384b3e669).

A reference pair is **exposed** (listed in `exposure-1.6.0.tsv`, columns property, field, kind, reason; kind = pair,
predicate or transfer) when any of these holds:
1. The blind brief states a ruling that decides it (its pair, its predicate or its transfer path).
2. It was exposed in iteration 4: elevation, original latitude, original longitude, collecting institution.
3. A skill text or example names its pair, its predicate or its transfer path, in this crosswalk's terms or in an
   example that a model can map one-to-one onto it.

The list is written after the skill and brief edits, audited by a reader who did not write them, and hashed before
wave 1. Scores report held-out recall with and without exposed pairs (`benchmark.py --exposure`).
