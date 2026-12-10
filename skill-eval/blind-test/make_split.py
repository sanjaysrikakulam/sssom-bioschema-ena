#!/usr/bin/env python3
"""Seeded train/heldout split of the reference's positive checklist pairs.

Pair key = the scorer's canonical key (compare_blind.canon_rows): subject = property name, object = canonical ENA
field. Pairs are grouped by kind (carrier / event / conditional / direct); each kind gets a training quota by
largest remainder, then the training pairs are drawn with random.Random(seed).

CLI: make_split.py REF_SSSOM --seed 20261209 --train 21 --out skill-eval/blind-test/split.tsv
"""
import argparse, hashlib, os, random, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compare_blind as cb  # noqa: E402

ROOT = cb.ROOT
CARRIERS = {"identifier", "alternateIdentifier", "sameAs", "isRelatedTo", "hasPart", "isPartOf"}
KINDS = ("conditional", "carrier", "event", "direct")


def kind_of(subject_label, field_label, disposition):
    if subject_label in CARRIERS:
        return "carrier"
    if (field_label or "").startswith("original"):
        return "event"
    if disposition in ("conditional", "lookup"):
        return "conditional"
    return "direct"


def positive_pairs(path):
    """Return ([(property, field, kind)], rows-read) for rows with neither side NoTermFound."""
    rows = cb.read(path)
    tidx, _ = cb.target_index()
    out, seen = [], set()
    for r in cb.canon_rows(rows, tidx):
        if r.get("subject_id") == cb.NTF or r.get("object_id") == cb.NTF:
            continue
        key = (r["_s"], r["_o"])
        if key in seen:
            continue
        seen.add(key)
        out.append((r["_s"], r["_o"], kind_of(r["_s"], r["_o"], r.get("disposition", ""))))
    return sorted(out), rows


def quotas(counts, n_train):
    total = sum(counts.values())
    q = {k: (counts[k] * n_train) // total for k in counts}
    rem = {k: (counts[k] * n_train) % total for k in counts}  # integer remainders, no float ties
    left = n_train - sum(q.values())
    for k in sorted(counts, key=lambda k: (-rem[k], -counts[k], k))[:left]:
        q[k] += 1
    return q


def make_split(pairs, seed, n_train):
    counts = Counter(k for _, _, k in pairs)
    q = quotas(counts, n_train)
    rng = random.Random(seed)
    out = []
    for kind in sorted(counts):
        group = sorted(p for p in pairs if p[2] == kind)
        train = set(rng.sample(group, q[kind]))
        out += [(p, f, k, "train" if (p, f, k) in train else "heldout") for p, f, k in group]
    return sorted(out, key=lambda x: (x[2], x[0], x[1]))


def write_split(ref, seed, n_train, out):
    pairs, _ = positive_pairs(ref)
    if not 0 <= n_train <= len(pairs):
        raise ValueError("--train %d is not within 0..%d pairs" % (n_train, len(pairs)))
    res = make_split(pairs, seed, n_train)
    with open(ref, "rb") as fh:
        sha = hashlib.sha256(fh.read()).hexdigest()
    rel = os.path.relpath(os.path.abspath(ref), ROOT)
    if rel.startswith(".."):
        raise ValueError("reference must be inside the repository")
    cnt = Counter((k, h) for _, _, k, h in res)
    kinds = sorted({k for _, _, k, _ in res}, key=lambda k: (KINDS.index(k)))
    kl = " ".join("%s %d/%d" % (k, cnt[(k, "train")], cnt[(k, "heldout")]) for k in kinds)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("# reference: %s sha256 %s\n# seed: %d\n# train: %d heldout: %d\n# kinds: %s\n"
                % (rel.replace(os.sep, "/"), sha, seed, n_train, len(res) - n_train, kl))
        f.write("property\tfield\tkind\thalf\n")
        for row in res:
            f.write("\t".join(row) + "\n")
    return res


def read_split(path, ref_pairs=None):
    out = {}
    header = False
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f.read().split("\n"), 1):
            if not line or line.startswith("#"):
                continue
            cols = line.split("\t")
            if not header:
                if cols != ["property", "field", "kind", "half"]:
                    raise ValueError("line %d: bad header" % n)
                header = True
                continue
            if len(cols) != 4 or not all(cols):
                raise ValueError("line %d: malformed" % n)
            if cols[3] not in ("train", "heldout"):
                raise ValueError("line %d: half must be train or heldout, got %r" % (n, cols[3]))
            key = (cols[0], cols[1])
            if key in out:
                raise ValueError("line %d: duplicate pair %r" % (n, key))
            out[key] = cols[3]
    if ref_pairs is not None and set(out) != set(ref_pairs):
        raise ValueError("pair set differs from reference: missing %s, extra %s"
                         % (sorted(set(ref_pairs) - set(out)), sorted(set(out) - set(ref_pairs))))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ref")
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--train", type=int, required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    try:
        if not os.path.isfile(a.ref):
            raise ValueError("reference file not found: %s" % a.ref)
        write_split(a.ref, a.seed, a.train, a.out)
    except (ValueError, OSError, KeyError) as e:
        print("make_split: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
