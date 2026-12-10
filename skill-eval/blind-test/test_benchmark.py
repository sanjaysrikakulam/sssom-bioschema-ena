"""Tests for the model-request counts in benchmark.py. Run from the repository root:
python3 -I skill-eval/blind-test/test_benchmark.py
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import benchmark as B  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SPLIT = os.path.join(HERE, "split.tsv")
ITER3 = os.path.join(HERE, "runs", "iteration-3", "sonnet")
REFS = ["1.4.2", "1.4.3"]
COLS = ["subject_id", "subject_label", "predicate_id", "object_id", "object_label"]


def write(lines):
    f = tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8")
    for e in lines:
        f.write((e if isinstance(e, str) else json.dumps(e)) + "\n")
    f.close()
    return f.name


class Requests(unittest.TestCase):
    def test_pi_counts_turn_end_events(self):
        log = write([{"type": "turn_start"}, {"type": "turn_end"}, {"type": "turn_start"}, {"type": "turn_end"},
                     {"type": "message_end", "message": {"role": "assistant"}}, "not json"])
        self.assertEqual(B.requests(log), 2)

    def test_claude_counts_distinct_assistant_message_ids(self):
        # Claude Code streams one event per content block; blocks of one API response share the message id.
        log = write([{"type": "assistant", "message": {"id": "m1"}}, {"type": "assistant", "message": {"id": "m1"}},
                     {"type": "user", "message": {"id": "u1"}}, {"type": "assistant", "message": {"id": "m2"}},
                     {"type": "result", "num_turns": 9}])
        self.assertEqual(B.requests(log), 2)

    def test_claude_session_file_counts_the_same_way(self):
        log = write([{"type": "assistant", "message": {"id": "a"}}, {"type": "assistant", "message": {"id": "b"}},
                     {"type": "assistant", "message": {"id": "b"}}])
        self.assertEqual(B.requests(log), 2)

    def test_codex_session_counts_token_count_events(self):
        log = write([{"type": "session_meta", "payload": {}},
                     {"type": "event_msg", "payload": {"type": "token_count", "info": {"n": 1}}},
                     {"type": "response_item", "payload": {"type": "reasoning"}},
                     {"type": "event_msg", "payload": {"type": "token_count", "info": {"n": 2}}}])
        self.assertEqual(B.requests(log), 2)

    def test_codex_token_count_without_usage_is_not_a_request(self):
        # rate-limit updates arrive as token_count events with info null
        log = write([{"type": "event_msg", "payload": {"type": "token_count", "info": None}},
                     {"type": "event_msg", "payload": {"type": "token_count", "info": {"total_token_usage": {}}}}])
        self.assertEqual(B.requests(log), 1)

    def test_mixed_events_use_the_harness_specific_count(self):
        # a pi log also carries message events; only turn_end counts, and a stray assistant event does not win
        log = write([{"type": "turn_end"}, {"type": "assistant", "message": {"id": "x"}},
                     {"type": "assistant", "message": {"id": "y"}}, {"type": "turn_end"}, {"type": "turn_end"}])
        self.assertEqual(B.requests(log), 3)

    def test_codex_exec_log_alone_has_no_request_count(self):
        log = write([{"type": "thread.started", "thread_id": "t"}, {"type": "turn.completed", "usage": {}}])
        self.assertIsNone(B.requests(log))


def tmpdir(case):
    d = tempfile.mkdtemp(prefix="bench-test-")
    case.addCleanup(shutil.rmtree, d, True)
    return d


def sssom(path, rows):
    """rows: (property, ERC000053 field label, predicate)."""
    with open(path, "w", encoding="utf-8") as f:
        f.write("\t".join(COLS) + "\n")
        for p, o, pred in rows:
            f.write("\t".join([f"x:{p}", p, pred, f"ERC000053:{o}", o]) + "\n")


def split_pairs():
    return sorted(B.M.read_split(SPLIT))


def run_main(*argv):
    return subprocess.run([sys.executable, "-I", os.path.join(HERE, "benchmark.py"), *argv],
                          capture_output=True, text=True, cwd=B.C.ROOT)


def make_attempt_tree(case, statuses):
    """runs/attempt-K/sonnet (copy of an iteration-3 run) + logs/attempt-K/sonnet.jsonl; returns (root, runs, logs)."""
    root = tmpdir(case)
    for k, st in enumerate(statuses, 1):
        run = os.path.join(root, "runs", f"attempt-{k}", "sonnet")
        shutil.copytree(ITER3, run)
        if st:
            with open(os.path.join(run, "RUN.meta"), "w") as f:
                f.write(f"status={st}\nattempt={k}\n")
        logd = os.path.join(root, "logs", f"attempt-{k}")
        os.makedirs(logd)
        with open(os.path.join(logd, "sonnet.jsonl"), "w") as f:
            f.write(json.dumps({"type": "result", "total_cost_usd": 0.5 * k,
                                "usage": {"input_tokens": 10 * k, "output_tokens": 5}}) + "\n")
        with open(os.path.join(logd, "sonnet.meta"), "w") as f:
            f.write(f"start=100\nend={100 + 60 * k}\nexit=0\n")
    return root


def collect_args(root, k, js, split=SPLIT, refs="1.4.2,1.4.3", iteration="4"):
    return ["collect", "--iteration", iteration, "--attempt", str(k), "--runs", os.path.join(root, "runs", f"attempt-{k}"),
            "--logs", os.path.join(root, "logs", f"attempt-{k}"), "--meta", "--refs", refs, "--split", split, "--json", js]


class Scoring(unittest.TestCase):
    def test_split_recall_counts(self):
        rp = {("a", "f1"): "skos:exactMatch", ("a", "f2"): "skos:exactMatch", ("b", "f3"): "skos:narrowMatch",
              ("c", "f4"): "skos:relatedMatch", ("d", "f5"): "skos:exactMatch"}
        half = {("a", "f1"): "train", ("a", "f2"): "train", ("b", "f3"): "train", ("c", "f4"): "heldout",
                ("d", "f5"): "heldout"}
        gp = {("a", "f1"): "skos:exactMatch", ("b", "f3"): "skos:exactMatch", ("c", "f4"): "skos:relatedMatch",
              ("x", "f9"): "skos:exactMatch"}
        s = B.split_scores(rp, gp, half)
        self.assertEqual((s["pairs"], s["n_ref"]), (4, 5))
        self.assertEqual(s["precision"], 0.75)
        self.assertEqual(s["recall"], 0.6)
        self.assertEqual(s["agreement"], 0.667)
        self.assertEqual(s["train"], {"recall": 0.667, "agreement": 0.5, "n_ref": 3, "n_shared": 2,
                                      "n_agree": 2, "n_same": 1})
        self.assertEqual(s["heldout"], {"recall": 0.5, "agreement": 1.0, "n_ref": 2, "n_shared": 1,
                                        "n_agree": 1, "n_same": 1})
        self.assertEqual(s["extra_pairs"], [["x", "f9"]])

    def test_extra_pair_not_in_any_half(self):
        rp = {("a", "f1"): "skos:exactMatch"}
        s = B.split_scores(rp, {("a", "f1"): "skos:exactMatch", ("z", "f2"): "skos:exactMatch"}, {("a", "f1"): "train"})
        self.assertEqual(s["precision"], 0.5)
        self.assertEqual(s["extra_pairs"], [["z", "f2"]])
        self.assertEqual(s["train"]["n_ref"], 1)
        self.assertEqual(s["heldout"]["n_ref"], 0)
        self.assertIsNone(s["heldout"]["recall"])
        self.assertEqual(s["heldout"]["n_shared"], 0)

    def test_unknown_target_counted_and_listed(self):
        d = tmpdir(self)
        sssom(os.path.join(d, "a.sssom.tsv"), [("identifier", "no such field", "skos:exactMatch")] +
              [(p, f, "skos:exactMatch") for p, f in split_pairs()[:2]])
        refs = B.load_refs(["1.4.3"], SPLIT)
        r = B.score_run(d, refs)["1.4.3"]
        self.assertEqual(r["unresolved"], ["?no such field"])
        self.assertIn(["identifier", "?no such field"], r["extra_pairs"])
        self.assertEqual(r["pairs"], 3)
        self.assertEqual(r["precision"], round(2 / 3, 3))

    def test_split_mismatch_exits_2(self):
        d = tmpdir(self)
        lines = open(SPLIT, encoding="utf-8").read().split("\n")
        bad = os.path.join(d, "split.tsv")
        open(bad, "w", encoding="utf-8").write("\n".join(lines[:-3]) + "\n")       # drops pairs
        dup = os.path.join(d, "dup.tsv")
        open(dup, "w", encoding="utf-8").write("\n".join(lines).rstrip("\n") + "\n" + lines[5] + "\n")
        js = os.path.join(d, "b.json")
        for sp in (bad, dup):
            p = run_main(*collect_args(d, 1, js, split=sp))
            self.assertEqual(p.returncode, 2, p.stderr)
            self.assertIn("split", p.stderr)
            self.assertFalse(os.path.exists(js))


class Collect(unittest.TestCase):
    def test_end_to_end_three_attempts(self):
        root = make_attempt_tree(self, ["ok", "failed", "ok"])
        js = os.path.join(root, "b.json")
        for k in (1, 2, 3):
            p = run_main(*collect_args(root, k, js))
            self.assertEqual(p.returncode, 0, p.stderr)
        data = json.load(open(js))["4"]
        mine = sorted(k for k in data if k.startswith("sonnet"))
        self.assertEqual(mine, ["sonnet", "sonnet@2", "sonnet@3"])
        self.assertEqual([data[k]["status"] for k in mine], ["ok", "failed", "ok"])
        self.assertEqual({data[k]["status"] for k in data if not k.startswith("sonnet")}, {"missing"})
        e = data["sonnet@3"]
        self.assertEqual((e["attempt"], e["seconds"]), (3, 180))
        self.assertEqual(sorted(e["by_ref"]), REFS)
        br = e["by_ref"]["1.4.3"]
        self.assertEqual(br["n_ref"], 35)
        self.assertEqual(br["train"]["n_ref"] + br["heldout"]["n_ref"], 35)
        out = os.path.join(root, "t.md")
        self.assertEqual(run_main("render", "--json", js, "--out", out).returncode, 0)
        md = open(out, encoding="utf-8").read()
        self.assertIn("mean ±", md)
        self.assertIn("failed", md)
        self.assertIn("Split", md)

    def test_missing_attempt_reported(self):
        root = make_attempt_tree(self, ["ok"])
        shutil.rmtree(os.path.join(root, "runs", "attempt-1", "sonnet"))
        os.makedirs(os.path.join(root, "runs", "attempt-1", "other"))
        js = os.path.join(root, "b.json")
        self.assertEqual(run_main(*collect_args(root, 1, js)).returncode, 0)
        e = json.load(open(js))["4"]["sonnet"]
        self.assertEqual((e["status"], e["attempt"]), ("missing", 1))
        out = os.path.join(root, "t.md")
        self.assertEqual(run_main("render", "--json", js, "--out", out).returncode, 0)
        self.assertIn("missing", open(out, encoding="utf-8").read())

    def test_rescore_without_logs(self):
        root = make_attempt_tree(self, ["ok"])
        js = os.path.join(root, "b.json")
        old = {"seconds": 77, "exit": 0, "tool_calls": 9, "outside_paths": [], "risky": [], "requests": 4,
               "tokens": {"input": 1, "cached_input": 0, "output": 2, "reasoning": 0, "cost_usd": 1.25}, "quality": {}}
        json.dump({"3": {"sonnet": old}}, open(js, "w"))
        p = run_main("rescore", "--iteration", "3", "--runs", os.path.join(root, "runs", "attempt-1"),
                     "--refs", "1.4.2,1.4.3", "--split", SPLIT, "--json", js)
        self.assertEqual(p.returncode, 0, p.stderr)
        e = json.load(open(js))["3"]["sonnet"]
        for k in ("seconds", "exit", "tool_calls", "requests", "tokens", "outside_paths", "risky"):
            self.assertEqual(e[k], old[k])
        self.assertNotIn("attempt", e)
        self.assertEqual(sorted(e["by_ref"]), REFS)
        self.assertIn("checklist", e["quality"])


class AuthorModel(unittest.TestCase):
    """opus (the author model) is a known agent, labelled as not comparable, and never reported missing."""
    def _with_opus(self):
        root = make_attempt_tree(self, ["ok"])
        shutil.copytree(os.path.join(root, "runs", "attempt-1", "sonnet"), os.path.join(root, "runs", "attempt-1", "opus"))
        for ext in (".jsonl", ".meta"):
            shutil.copy(os.path.join(root, "logs", "attempt-1", "sonnet" + ext), os.path.join(root, "logs", "attempt-1", "opus" + ext))
        return root

    def test_opus_is_an_agent_but_not_compared(self):
        self.assertIn("opus", B.AGENTS)
        self.assertEqual(B.COMPARED, ["sonnet", "codex", "pi-qwen", "pi-qwen-local", "pi-deepseek"])
        self.assertIn("not comparable", B.LABEL["opus"])

    def test_pi_qwen_local_is_its_own_agent(self):
        # From iteration-7 probe 4 on, Qwen runs on the local vLLM (FP8, 120k context): its own row, never merged with pi-qwen.
        self.assertNotEqual(B.LABEL["pi-qwen-local"], B.LABEL["pi-qwen"])
        self.assertIn("local", B.LABEL["pi-qwen-local"])
        it = {"pi-qwen": {"status": "ok"}, "pi-qwen-local": {"status": "ok"}, "pi-qwen-local@2": {"status": "failed"}}
        self.assertEqual([(ag, k) for ag, k, _ in B.entries(it)], [("pi-qwen", 1), ("pi-qwen-local", 1), ("pi-qwen-local", 2)])
        md = "\n".join(B.probe_sections({"7-probe-4": {"pi-qwen-local": {"status": "ok", "seconds": 60, "by_ref": {}}}},
                                         ["7-probe-4"]))
        self.assertIn("One attempt each of pi-qwen-local with", md)   # only the agents that ran in that probe

    def test_collect_only_selected_agents_leaves_others(self):
        root = self._with_opus()
        js = os.path.join(root, "b.json")
        self.assertEqual(run_main(*collect_args(root, 1, js), "--agents", "sonnet").returncode, 0)
        before = json.load(open(js))["4"]["sonnet"]
        p = run_main(*collect_args(root, 1, js), "--agents", "opus")
        self.assertEqual(p.returncode, 0, p.stderr)
        data = json.load(open(js))["4"]
        self.assertEqual(sorted(data), ["opus", "sonnet"])
        self.assertEqual(data["sonnet"], before)
        self.assertEqual(data["opus"]["status"], "ok")
        out = os.path.join(root, "t.md")
        self.assertEqual(run_main("render", "--json", js, "--out", out).returncode, 0)
        self.assertIn("Opus (author model, not comparable)", open(out, encoding="utf-8").read())

    def test_absent_opus_is_not_missing(self):
        root = make_attempt_tree(self, ["ok"])
        js = os.path.join(root, "b.json")
        self.assertEqual(run_main(*collect_args(root, 1, js)).returncode, 0)
        data = json.load(open(js))["4"]
        self.assertNotIn("opus", data)
        self.assertEqual(data["codex"]["status"], "missing")

    def test_rescore_only_selected_agents(self):
        root = self._with_opus()
        js = os.path.join(root, "b.json")
        self.assertEqual(run_main(*collect_args(root, 1, js)).returncode, 0)
        data = json.load(open(js))
        data["4"]["sonnet"]["by_ref"] = "untouched"
        json.dump(data, open(js, "w"))
        p = run_main("rescore", "--iteration", "4", "--runs", os.path.join(root, "runs", "attempt-1"), "--refs",
                     "1.4.2,1.4.3", "--split", SPLIT, "--json", js, "--agents", "opus")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(json.load(open(js))["4"]["sonnet"]["by_ref"], "untouched")


class Render(unittest.TestCase):
    def test_render_iterations_1_3_unchanged(self):
        d = tmpdir(self)
        out = os.path.join(d, "t.md")
        B.main(["render", "--json", os.path.join(HERE, "benchmark.json"), "--out", out])
        self.assertEqual(open(out, encoding="utf-8").read(),
                         open(os.path.join(HERE, "benchmark_tables.md"), encoding="utf-8").read())

    def test_mean_and_spread_of_attempts(self):
        def entry(k, st, rec, secs):
            br = {"pairs": 35, "precision": 1.0, "recall": rec, "agreement": 0.5, "n_ref": 35, "extra_pairs": [],
                  "unresolved": [], "train": {"recall": rec, "agreement": 0.5, "n_ref": 21, "n_shared": 10},
                  "heldout": {"recall": rec, "agreement": 0.5, "n_ref": 14, "n_shared": 7}}
            return {"attempt": k, "status": st, "seconds": secs, "exit": 0, "tool_calls": 10, "outside_paths": [],
                    "risky": [], "requests": None, "quality": {}, "by_ref": {"1.4.3": br},
                    "tokens": {"input": 1000, "cached_input": 0, "output": 10, "reasoning": 0, "cost_usd": 1.0}}
        d = tmpdir(self)
        js, out = os.path.join(d, "b.json"), os.path.join(d, "t.md")
        data = {"4": {"sonnet": entry(1, "ok", 0.6, 60), "sonnet@2": entry(2, "ok", 0.8, 120),
                      "sonnet@3": entry(3, "failed", 0.1, 600)}}
        json.dump(data, open(js, "w"))
        B.main(["render", "--json", js, "--out", out])
        md = open(out, encoding="utf-8").read()
        mean = [l for l in md.split("\n") if l.startswith("| mean")]
        self.assertEqual(len(mean), 1)
        self.assertIn("70 %", mean[0])           # mean of 60 and 80 only, the failed attempt is left out
        self.assertIn("(60–80 %)", mean[0])
        self.assertIn("1 of 3", md)

    def test_mixed_old_new_json_renders(self):
        d = tmpdir(self)
        data = json.load(open(os.path.join(HERE, "benchmark.json")))
        new = json.loads(json.dumps(data["3"]["sonnet"]))
        new.update({"status": "ok", "attempt": 1, "by_ref": {"1.4.3": {
            "pairs": 30, "precision": 0.9, "recall": 0.8, "agreement": 0.7, "n_ref": 35, "extra_pairs": [],
            "unresolved": [], "train": {"recall": 0.8, "agreement": 0.7, "n_ref": 21, "n_shared": 17},
            "heldout": {"recall": 0.8, "agreement": 0.7, "n_ref": 14, "n_shared": 11}}}})
        data["4"] = {"sonnet": new}
        data["2"]["sonnet"]["by_ref"] = new["by_ref"]           # an old iteration after rescore
        js, out = os.path.join(d, "b.json"), os.path.join(d, "t.md")
        json.dump(data, open(js, "w"))
        B.main(["render", "--json", js, "--out", out])
        md = open(out, encoding="utf-8").read()
        base = open(os.path.join(HERE, "benchmark_tables.md"), encoding="utf-8").read()
        self.assertTrue(md.startswith(base.split("### Iteration 3, all agents")[0].split("### Token usage")[0]))
        self.assertIn("17/21", md)


def split_for(case, version, train):
    """A split of the reference snapshot `version` (make_split.py, seed 20261209) in a temp dir; returns its path."""
    ref = os.path.join(B.C.ROOT, "mapping", "versions", version, "bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv")
    out = os.path.join(tmpdir(case), f"split-{version}.tsv")
    B.M.write_split(ref, 20261209, train, out)
    return out


def exposure(path, pairs, kind="pair"):
    with open(path, "w", encoding="utf-8") as f:
        f.write("# test exposure\nproperty\tfield\tkind\treason\n")
        for p, o in pairs:
            f.write(f"{p}\t{o}\t{kind}\tstated in the brief\n")
    return path


class PerReference(unittest.TestCase):
    def test_split_per_reference(self):
        d = tmpdir(self)
        s150 = split_for(self, "1.5.0", 30)
        refs = B.parse_refs("1.4.3,1.5.0", f"1.4.3={SPLIT},1.5.0={s150}", None)
        self.assertEqual(refs["1.4.3"][2].keys(), refs["1.4.3"][3].keys())
        self.assertEqual(len(refs["1.5.0"][2]), 50)
        self.assertEqual(sum(h == "train" for h in refs["1.5.0"][3].values()), 30)

    def test_single_split_still_applies_to_all_refs(self):
        refs = B.parse_refs("1.4.2,1.4.3", SPLIT, None)
        self.assertEqual(sorted(refs), ["1.4.2", "1.4.3"])

    def test_split_missing_for_a_reference_exits_2(self):
        d = tmpdir(self)
        js = os.path.join(d, "b.json")
        p = run_main(*collect_args(d, 1, js, split=f"1.4.3={SPLIT}", refs="1.4.3,1.5.0"))
        self.assertEqual(p.returncode, 2, p.stderr)
        self.assertIn("1.5.0", p.stderr)
        self.assertFalse(os.path.exists(js))

    def test_one_split_for_different_references_exits_2(self):
        d = tmpdir(self)
        js = os.path.join(d, "b.json")
        p = run_main(*collect_args(d, 1, js, split=SPLIT, refs="1.4.3,1.5.0"))
        self.assertEqual(p.returncode, 2, p.stderr)
        self.assertIn("split", p.stderr)

    def test_heldout_without_exposed_pairs(self):
        rp = {("a", "f1"): "skos:exactMatch", ("c", "f4"): "skos:closeMatch", ("d", "f5"): "skos:exactMatch",
              ("e", "f6"): "skos:narrowMatch"}
        half = {("a", "f1"): "train", ("c", "f4"): "heldout", ("d", "f5"): "heldout", ("e", "f6"): "heldout"}
        gp = {("c", "f4"): "skos:closeMatch", ("e", "f6"): "skos:closeMatch"}
        s = B.split_scores(rp, gp, half, exposed={("c", "f4")})
        self.assertEqual(s["heldout"], {"recall": 0.667, "agreement": 0.5, "n_ref": 3, "n_shared": 2,
                                        "n_agree": 2, "n_same": 1})
        self.assertEqual(s["heldout_unexposed"], {"recall": 0.5, "agreement": 0.0, "n_ref": 2, "n_shared": 1,
                                                  "n_agree": 1, "n_same": 0})
        self.assertEqual(s["exposed"], [["c", "f4", "pair"]])
        self.assertNotIn("heldout_unexposed", B.split_scores(rp, gp, half))

    def test_exposure_kinds_only_affect_their_measure(self):
        rp = {("c", "f4"): "skos:closeMatch", ("d", "f5"): "skos:exactMatch", ("e", "f6"): "skos:narrowMatch"}
        half = {k: "heldout" for k in rp}
        gp = {("c", "f4"): "skos:closeMatch", ("d", "f5"): "skos:exactMatch", ("e", "f6"): "skos:closeMatch"}
        # transfer: no effect on pairs or predicates; predicate: kept for recall, left out of agreement
        s = B.split_scores(rp, gp, half, exposed={("c", "f4"): {"transfer"}, ("d", "f5"): {"predicate"}})
        self.assertEqual(s["heldout_unexposed"], {"recall": 1.0, "agreement": 0.5, "n_ref": 3, "n_shared": 3,
                                                  "n_agree": 2, "n_same": 1})
        self.assertEqual(s["exposed"], [["c", "f4", "transfer"], ["d", "f5", "predicate"]])

    def test_read_exposure_keeps_kinds(self):
        d = tmpdir(self)
        p0, p1 = split_pairs()[:2]
        path = os.path.join(d, "ex.tsv")
        with open(path, "w", encoding="utf-8") as f:
            f.write("property\tfield\tkind\treason\n")
            f.write(f"{p0[0]}\t{p0[1]}\tpair\tr\n{p0[0]}\t{p0[1]}\ttransfer\tr\n{p1[0]}\t{p1[1]}\ttransfer\tr\n")
        ex = B.read_exposure(path, B.M.read_split(SPLIT))
        self.assertEqual(ex, {tuple(p0): {"pair", "transfer"}, tuple(p1): {"transfer"}})

    def test_exposure_pair_not_in_split_exits_2(self):
        d = tmpdir(self)
        ex = exposure(os.path.join(d, "ex.tsv"), [("noSuchProperty", "sex")])
        with self.assertRaises(ValueError) as cm:
            B.parse_refs("1.4.3", SPLIT, f"1.4.3={ex}")
        self.assertIn("noSuchProperty", str(cm.exception))

    def test_exposure_bad_kind_exits_2(self):
        d = tmpdir(self)
        ex = exposure(os.path.join(d, "ex.tsv"), [split_pairs()[0]], kind="maybe")
        with self.assertRaises(ValueError):
            B.parse_refs("1.4.3", SPLIT, f"1.4.3={ex}")

    def test_collect_with_exposure_and_render(self):
        root = make_attempt_tree(self, ["ok"])
        js = os.path.join(root, "b.json")
        held = [k for k, h in B.M.read_split(SPLIT).items() if h == "heldout"][:2]
        ex = exposure(os.path.join(root, "ex.tsv"), held)
        p = run_main(*collect_args(root, 1, js, refs="1.4.3"), "--exposure", f"1.4.3={ex}")
        self.assertEqual(p.returncode, 0, p.stderr)
        b = json.load(open(js))["4"]["sonnet"]["by_ref"]["1.4.3"]
        self.assertEqual(b["heldout_unexposed"]["n_ref"], b["heldout"]["n_ref"] - 2)
        out = os.path.join(root, "t.md")
        p = run_main("render", "--json", js, "--out", out)
        self.assertEqual(p.returncode, 0, p.stderr)
        md = open(out, encoding="utf-8").read()
        self.assertIn("Heldout recall without exposed", md)
        n = b["heldout_unexposed"]
        self.assertIn(f"({n['n_shared']}/{n['n_ref']})", md)


class Iteration6(unittest.TestCase):
    """Iteration 6: its own exposure list, value_transformation length, token cells; iterations 1-5 render as before."""
    def test_quality_mean_value_transformation_length(self):
        d = tmpdir(self)
        with open(os.path.join(d, "run.sssom.tsv"), "w", encoding="utf-8") as f:
            f.write("\t".join(COLS + ["value_transformation"]) + "\n")
            for p, o, vt in [("sex", "sex", "abcd"), ("dateCollected", "collection date", "ab"),
                             ("name", None, "xxxxxxxxxx")]:
                oid, ol = (f"ERC000053:{o}", o) if o else ("sssom:NoTermFound", "")
                f.write("\t".join([f"x:{p}", p, "skos:exactMatch", oid, ol, vt]) + "\n")
        q = B.quality(d)
        self.assertEqual(q["vt_mean_len"], 3.0)           # positive checklist rows only
        self.assertEqual(q["vt_rows"], 2)

    def _entry(self, k, vt, tokens=(1000, 10)):
        br = {"pairs": 50, "precision": 0.9, "recall": 0.8, "agreement": 0.95, "n_ref": 53, "extra_pairs": [],
              "unresolved": [], "train": {"recall": 0.8, "agreement": 1.0, "n_ref": 32, "n_shared": 25},
              "heldout": {"recall": 0.8, "agreement": 0.9, "n_ref": 21, "n_shared": 17}}
        return {"attempt": k, "status": "ok", "seconds": 600, "exit": 0, "tool_calls": 10, "outside_paths": [],
                "risky": [], "requests": None, "quality": {"vt_mean_len": vt, "vt_rows": 50}, "by_ref": {"1.7.0": br},
                "tokens": {"input": tokens[0], "cached_input": 0, "output": tokens[1], "reasoning": 0, "cost_usd": None}}

    def test_render_iteration6_cost_columns_only_for_6(self):
        d = tmpdir(self)
        js, out = os.path.join(d, "b.json"), os.path.join(d, "t.md")
        old = self._entry(1, 99.0)
        old["by_ref"] = {"1.6.1": old.pop("by_ref")["1.7.0"]}
        data = {"5": {"codex": old},
                "6": {"codex": self._entry(1, 120.5), "codex@2": self._entry(2, 80.5, tokens=(0, 0)),
                      "opus": self._entry(1, 300.0)}}
        json.dump(data, open(js, "w"))
        B.main(["render", "--json", js, "--out", out])
        md = open(out, encoding="utf-8").read()
        sec5 = md.split("iteration 5, attempts")[1].split("###")[0]
        sec6 = md.split("Codex + gpt-6.2-sol, iteration 6, attempts")[1].split("###")[0]
        self.assertNotIn("value_transformation", sec5)
        self.assertIn("Mean value_transformation length (chars)", sec6)
        self.assertIn("| 120.5 |", sec6)
        self.assertIn("not logged", sec6)                  # zero tokens: the log had no usage events
        self.assertIn("100.5 ± 28.3 (80.5–120.5)", sec6)   # mean line over both ok attempts
        self.assertIn("Claude Code + Opus (author model, not comparable), iteration 6", md)

    def _collect(self, iteration, ex_name, with_exposure=True):
        root = make_attempt_tree(self, ["ok"])
        js = os.path.join(root, "b.json")
        held = [k for k, h in B.M.read_split(SPLIT).items() if h == "heldout"][:1]
        ex = exposure(os.path.join(root, ex_name), held)
        extra = ["--exposure", f"1.4.3={ex}"] if with_exposure else []
        return run_main(*collect_args(root, 1, js, refs="1.4.3", iteration=iteration), *extra)

    def _collect6(self, exposure_arg, refs="1.7.0", rescore_exposure=None):
        """Iteration 6 against the real reference 1.7.0, split-1.6.0.tsv and (unless replaced) exposure-1.7.0.tsv."""
        root = make_attempt_tree(self, ["ok"])
        js = os.path.join(root, "b.json")
        args = collect_args(root, 1, js, split=os.path.join(HERE, "split-1.6.0.tsv"), refs=refs, iteration="6")
        extra = ["--exposure", exposure_arg] if exposure_arg else []
        p = run_main(*args, *extra)
        if rescore_exposure and p.returncode == 0:
            rs = ["rescore", "--iteration", "6", "--attempt", "1", "--runs", args[args.index("--runs") + 1],
                  "--refs", refs, "--split", args[args.index("--split") + 1], "--json", js]
            p = run_main(*rs, "--exposure", rescore_exposure)
        return p, js

    def test_iteration6_exposure_assignment_is_checked(self):
        real, old = os.path.join(HERE, "exposure-1.7.0.tsv"), os.path.join(HERE, "exposure-1.6.0.tsv")
        p, js = self._collect6(f"1.7.0={real}")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("heldout_unexposed", json.load(open(js))["6"]["sonnet"]["by_ref"]["1.7.0"])
        renamed = os.path.join(tmpdir(self), "exposure-1.7.0.tsv")
        shutil.copy(old, renamed)
        for arg in (None, f"1.6.1={real}", f"1.7.0={old}", f"1.7.0={renamed}", f"1.7.0={real},1.6.1={real}"):
            p, _ = self._collect6(arg)
            self.assertEqual(p.returncode, 2, arg)
            self.assertIn("exposure", p.stderr)
        p, _ = self._collect6(f"1.7.0={real}", refs="1.6.1,1.7.0")      # a list for one of two references only
        self.assertEqual(p.returncode, 2)
        p, _ = self._collect6(f"1.7.0={real}", rescore_exposure=f"1.6.1={real}")   # rescore checks the same way
        self.assertEqual(p.returncode, 2)

    def test_heldout_unexposed_agreement_counts_leave_out_predicate_exposures(self):
        rp = {("a", "f1"): "skos:exactMatch", ("b", "f2"): "skos:exactMatch", ("c", "f3"): "skos:narrowMatch"}
        half = {k: "heldout" for k in rp}
        gp = {("a", "f1"): "skos:narrowMatch", ("b", "f2"): "skos:exactMatch", ("c", "f3"): "skos:narrowMatch"}
        r = B.split_scores(rp, gp, half, {("c", "f3"): {"predicate"}})
        x = r["heldout_unexposed"]
        self.assertEqual((x["n_same"], x["n_agree"], x["n_shared"]), (1, 2, 3))
        md = "\n".join(B.split_sections({"6": {"codex": {"by_ref": {"1.7.0": r}}}}, ["6"]))
        self.assertIn("50 % (1/2)", md)                                   # not (2/3) from n_shared
        legacy = dict(r, heldout_unexposed={"recall": 1.0, "agreement": 0.9, "n_ref": 21, "n_shared": 17})
        md = "\n".join(B.split_sections({"5": {"codex": {"by_ref": {"1.6.1": legacy}}}}, ["5"]))
        self.assertIn("90 % (15/17)", md)                                 # archived JSON renders as before

    def test_vt_missing_and_no_positive_row(self):
        d = tmpdir(self)
        with open(os.path.join(d, "run.sssom.tsv"), "w", encoding="utf-8") as f:
            f.write("\t".join(COLS + ["value_transformation"]) + "\n")
            for p, o, vt in [("sex", "sex", "abcd"), ("dateCollected", "collection date", "")]:
                f.write("\t".join([f"x:{p}", p, "skos:exactMatch", f"ERC000053:{o}", o, vt]) + "\n")
        q = B.quality(d)
        self.assertEqual((q["vt_mean_len"], q["vt_rows"], q["vt_missing"]), (4.0, 1, 1))
        with open(os.path.join(d, "run.sssom.tsv"), "w", encoding="utf-8") as f:
            f.write("\t".join(COLS + ["value_transformation"]) + "\n")
            f.write("\t".join(["x:name", "name", "skos:exactMatch", "sssom:NoTermFound", "", "x"]) + "\n")
        q = B.quality(d)
        self.assertEqual((q["vt_mean_len"], q["vt_rows"], q["vt_missing"]), (None, 0, 0))

    def test_tokens_logged_explicitly_and_zero_cost_shown(self):
        d = tmpdir(self)
        log = os.path.join(d, "a.jsonl")
        with open(log, "w") as f:
            f.write(json.dumps({"type": "turn.completed", "usage": {"input_tokens": 0, "output_tokens": 0}}) + "\n")
        self.assertTrue(B.tokens(log)["logged"])
        open(log, "w").close()
        self.assertFalse(B.tokens(log)["logged"])
        js, out = os.path.join(d, "b.json"), os.path.join(d, "t.md")
        e = self._entry(1, 10.0, tokens=(0, 0))
        e["tokens"].update(cost_usd=0.0, logged=True)
        json.dump({"6": {"codex": e}}, open(js, "w"))
        B.main(["render", "--json", js, "--out", out])
        sec6 = open(out, encoding="utf-8").read().split("iteration 6, attempts")[1]
        self.assertIn("$0.00", sec6)
        self.assertNotIn("not logged", sec6)

    def test_iterations_4_5_keep_exposure_1_6_0(self):
        self.assertEqual(self._collect("5", "exposure-1.6.0.tsv").returncode, 0)
        p = self._collect("5", "exposure-1.7.0.tsv")
        self.assertEqual(p.returncode, 2)
        self.assertIn("exposure-1.6.0.tsv", p.stderr)
        self.assertEqual(self._collect("4", "exposure-1.7.0.tsv").returncode, 2)


class Iteration7(unittest.TestCase):
    """Iteration 7: accepted alternative predicates, the fixed never-exposed held-out set, agreement on common pairs."""
    ACC = {("hasPart", "relationship"): {"skos:narrowMatch"}, ("isPartOf", "relationship"): {"skos:narrowMatch"},
           ("isRelatedTo", "symbiont"): {"skos:relatedMatch"}}

    def test_accepted_file_matches_reference_1_7_0(self):
        acc = B.read_accepted(os.path.join(HERE, "accepted-predicates-1.7.0.tsv"), "1.7.0")
        self.assertEqual(acc, self.ACC)
        self.assertNotIn(("project", "project name"), acc)              # owner ruling: stays strict

    def test_accepted_file_with_wrong_reference_predicate_is_refused(self):
        d = tmpdir(self)
        p = os.path.join(d, "acc.tsv")
        with open(p, "w") as f:
            f.write("subject_id\tobject_id\treference_predicate\talso_accepted\treason\n"
                    "x:hasPart\tERC000053:relationship\tskos:exactMatch\tskos:narrowMatch\twhy\n")
        with self.assertRaises(ValueError):
            B.read_accepted(p, "1.7.0")

    def test_split_scores_counts_accepted_alternative_as_same(self):
        rp = {("hasPart", "relationship"): "skos:broadMatch", ("project", "project name"): "skos:exactMatch"}
        half = {k: "heldout" for k in rp}
        gp = {("hasPart", "relationship"): "skos:narrowMatch", ("project", "project name"): "skos:narrowMatch"}
        self.assertEqual(B.split_scores(rp, gp, half)["agreement"], 0.0)
        r = B.split_scores(rp, gp, half, accepted=self.ACC)
        self.assertEqual(r["agreement"], 0.5)
        self.assertEqual((r["heldout"]["n_same"], r["heldout"]["n_agree"]), (1, 2))

    def test_accepted_only_from_iteration_7(self):
        self.assertIsNone(B.accepted_for(6))
        self.assertEqual(B.accepted_for(7), {"1.7.0": self.ACC, "1.7.1": Strict171.ACC171})   # 1.7.1: 3b, B6b
        self.assertEqual(B.EXPOSURE_FOR[7], "exposure-1.7.0.tsv")

    def test_score_run_stores_run_pairs(self):
        d = tmpdir(self)
        sssom(os.path.join(d, "r.sssom.tsv"), [("hasPart", "relationship", "skos:narrowMatch"),
                                               ("sex", "sex", "skos:exactMatch")])
        refs = B.load_refs(["1.7.0"], os.path.join(HERE, "split-1.6.0.tsv"))
        r = B.score_run(d, refs, {"1.7.0": self.ACC})["1.7.0"]
        self.assertEqual(r["run_pairs"], [["hasPart", "relationship", "skos:narrowMatch"], ["sex", "sex", "skos:exactMatch"]])
        self.assertEqual(r["agreement"], 1.0)
        self.assertEqual(B.score_run(d, refs)["1.7.0"]["agreement"], 0.5)

    def test_fixed_heldout_file_is_the_derivation(self):
        split = os.path.join(HERE, "split-1.6.0.tsv")
        want = B.derive_fixed_heldout(split, [os.path.join(HERE, B.EXPOSURE_FOR[i]) for i in (5, 6, 7)])
        got = B.read_fixed_heldout(os.path.join(HERE, B.FIXED_HELDOUT))
        self.assertEqual(got, want)
        half = B.M.read_split(split)
        self.assertTrue(all(half[k] == "heldout" for k in got))
        self.assertEqual(len(got), 16)
        self.assertNotIn(("dateCollected", "collection date"), got)    # pair-exposed in iteration 5's list

    def test_fixed_recall_and_common_pair_agreement(self):
        fixed = {("a", "f1"), ("b", "f2")}
        rp = {("a", "f1"): "skos:exactMatch", ("b", "f2"): "skos:exactMatch", ("c", "f3"): "skos:broadMatch"}
        self.assertEqual(B.fixed_recall({("a", "f1"): "skos:narrowMatch", ("c", "f3"): "x"}, fixed), (1, 2))
        it_a = [{("a", "f1"): "skos:exactMatch", ("c", "f3"): "skos:narrowMatch"}, {("a", "f1"): "skos:narrowMatch"}]
        it_b = [{("c", "f3"): "skos:narrowMatch", ("b", "f2"): "skos:exactMatch"}]
        common, a, b = B.common_agreement(it_a, it_b, rp)
        self.assertEqual(common, 1)                                       # only c -> f3 is in both
        self.assertEqual((a, b), ((0, 1), (0, 1)))
        _, a, b = B.common_agreement(it_a, it_b, rp, {("c", "f3"): {"skos:narrowMatch"}})
        self.assertEqual((a, b), ((1, 1), (1, 1)))

    def _e(self, k, pairs, ref="1.7.0"):
        e = Iteration6._entry(None, k, 10.0)
        e["by_ref"] = {ref: dict(e["by_ref"]["1.7.0"], run_pairs=[list(p) for p in pairs])}
        return e

    def test_render_like_for_like_sections(self):
        d = tmpdir(self)
        js, out = os.path.join(d, "b.json"), os.path.join(d, "t.md")
        p5 = [("hasPart", "relationship", "skos:broadMatch"), ("cellType", "culture or strain id", "skos:narrowMatch")]
        p6 = [("hasPart", "relationship", "skos:narrowMatch"), ("cellType", "culture or strain id", "skos:narrowMatch")]
        data = {"5": {"codex": self._e(1, p5, "1.6.1")}, "6": {"codex": self._e(1, p6)}}
        json.dump(data, open(js, "w"))
        md = B.like_for_like_sections(data, ["5", "6"])
        text = "\n".join(md)
        self.assertIn("it6, rescored with accepted alternatives", text)
        self.assertIn("fixed never-exposed held-out recall", text)
        self.assertIn("iterations 5 and 6", text)
        self.assertIn("| Codex + gpt-6.2-sol | 1 | 1/16 | 1/16 |", text)
        self.assertNotIn("iterations 6 and 7", text)
        self.assertEqual(B.like_for_like_sections({"6": {"codex": {"attempt": 1, "status": "ok", "by_ref": {}}}}, ["6"]), [])
        B.main(["render", "--json", js, "--out", out])
        self.assertIn("rescored with accepted alternatives", open(out, encoding="utf-8").read())

    def test_render_iterations_1_6_unchanged_without_run_pairs(self):
        d = tmpdir(self)
        out = os.path.join(d, "t.md")
        B.main(["render", "--json", os.path.join(HERE, "benchmark.json"), "--out", out])
        md = open(out, encoding="utf-8").read()
        before = md.split("\n### Like-for-like")[0]
        self.assertEqual(before, open(os.path.join(HERE, "benchmark_tables.md"), encoding="utf-8").read().split(
            "\n### Like-for-like")[0])


class Reference171(unittest.TestCase):
    """Iteration 7 is scored against reference 1.7.1 (owner decision 3b): 1.7.0 minus identifier -> tolid."""
    GONE = ("identifier", "tolid")

    def test_reference_1_7_1_is_1_7_0_minus_identifier_tolid(self):
        a, b = B.ref_predicates("1.7.0"), B.ref_predicates("1.7.1")
        self.assertEqual(set(a) - set(b), {self.GONE})
        self.assertEqual(set(b) - set(a), set())
        self.assertTrue(all(a[k] == b[k] for k in b))
        self.assertEqual(B.C.target_index("1.7.0"), B.C.target_index("1.7.1"))   # stored run pairs carry over

    def test_split_1_7_1_is_split_1_6_0_minus_the_pair(self):
        old = B.M.read_split(os.path.join(HERE, "split-1.6.0.tsv"))
        path = os.path.join(HERE, "split-1.7.1.tsv")
        new = B.M.read_split(path, B.ref_predicates("1.7.1").keys())
        self.assertEqual({k: h for k, h in old.items() if k != self.GONE}, new)
        head = open(path, encoding="utf-8").read()
        ref = os.path.join(B.C.ROOT, "mapping/versions/1.7.1/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv")
        sha = hashlib.sha256(open(ref, "rb").read()).hexdigest()
        self.assertIn("# reference: mapping/versions/1.7.1/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv "
                      "sha256 " + sha, head)
        self.assertIn("# train: 32 heldout: 20", head)
        self.assertIn("# kinds: conditional 19/12 carrier 11/6 event 2/2", head)
        self.assertIn("split-1.6.0.tsv", head)
        self.assertIn("3b", head)

    def test_fixed_heldout_1_7_1_is_the_derivation(self):
        exps = [os.path.join(HERE, B.EXPOSURE_FOR[i]) for i in (5, 6, 7)]
        keep = B.ref_predicates("1.7.1")
        want = B.derive_fixed_heldout(os.path.join(HERE, "split-1.6.0.tsv"), exps, keep)
        got = B.read_fixed_heldout(os.path.join(HERE, B.FIXED_HELDOUT_171))
        self.assertEqual(got, want)
        self.assertEqual(got, B.read_fixed_heldout(os.path.join(HERE, B.FIXED_HELDOUT)) - {self.GONE})
        self.assertEqual(len(got), 15)
        half = B.M.read_split(os.path.join(HERE, "split-1.7.1.tsv"))
        self.assertTrue(all(half[k] == "heldout" for k in got))

    def test_accepted_alternatives_hold_for_1_7_1(self):
        self.assertEqual(B.accepted_for(7)["1.7.1"], Strict171.ACC171)   # 1.7.0's three plus studyTitle (B6b)
        self.assertIsNone(B.accepted_for(6))

    def _prep(self, refs, split, exposure):
        return B.prepare(argparse.Namespace(iteration=7, refs=refs, split=split, exposure=exposure))

    def test_iteration_7_scored_against_1_7_1_with_split_1_7_1_only(self):
        exp, s171 = os.path.join(HERE, "exposure-1.7.0.tsv"), os.path.join(HERE, "split-1.7.1.tsv")
        refs = self._prep("1.7.1", s171, f"1.7.1={exp}")
        self.assertEqual(list(refs), ["1.7.1"])
        self.assertEqual(len(refs["1.7.1"][2]), 52)
        self.assertEqual(B.REF_FOR[7], {"1.7.1": "split-1.7.1.tsv"})
        for r, s, e in (("1.7.0", os.path.join(HERE, "split-1.6.0.tsv"), f"1.7.0={exp}"),
                        ("1.7.1", os.path.join(HERE, "split-1.6.0.tsv"), f"1.7.1={exp}"),
                        ("1.7.0,1.7.1", s171, f"1.7.0={exp},1.7.1={exp}")):
            with self.assertRaises(ValueError):
                self._prep(r, s, e)
        B.check_reference(6, "1.7.0", os.path.join(HERE, "split-1.6.0.tsv"))     # iterations 1-6: no change

    def _e(self, k, pairs, ref):
        return Iteration7._e(None, k, pairs, ref)

    def test_like_for_like_against_1_7_1_added_and_1_7_0_block_unchanged(self):
        p5 = [("hasPart", "relationship", "skos:broadMatch"), ("identifier", "tolid", "skos:narrowMatch")]
        p6 = [("hasPart", "relationship", "skos:narrowMatch"), ("identifier", "tolid", "skos:narrowMatch")]
        p7 = [("hasPart", "relationship", "skos:narrowMatch"), ("alternateIdentifier", "tolid", "skos:narrowMatch")]
        data = {"5": {"codex": self._e(1, p5, "1.6.1")}, "6": {"codex": self._e(1, p6, "1.7.0")}}
        both = B.like_for_like_sections(data, ["5", "6"])
        old = both[:next(n for n, x in enumerate(both) if x.startswith("### Like-for-like against reference 1.7.1")) - 1]
        data7 = dict(data, **{"7": {"codex": self._e(1, p7, "1.7.1")}})
        md = B.like_for_like_sections(data7, ["5", "6", "7"])
        self.assertEqual(md[:len(old)], old)          # the 1.7.0 block does not move when iteration 7 is added
        new = "\n".join(md[len(old):])
        self.assertIn("### Like-for-like against reference 1.7.1", new)
        self.assertIn("| Codex + gpt-6.2-sol | 1 | 0/15 | 0/15 | 1/15 |", new)   # identifier -> tolid no longer counts
        self.assertIn("iterations 5 and 6", new)
        self.assertIn("iterations 6 and 7", new)
        self.assertIn("| Codex + gpt-6.2-sol | 1 | 0 % (0/1) | 100 % (1/1) |", new)   # it6 strict vs accepted, 1.7.1
        self.assertIn("1/16 | 1/16 |", "\n".join(old))
        self.assertNotIn("1.7.1", "\n".join(old))


class Strict171(unittest.TestCase):
    """Iteration-7 additions: strict exposure list and fixed set (B4c), accepted extras (B2a), accepted studyTitle
    predicate (B6b), doubtful rows (B8b), like-for-like overall scores against 1.7.1 (A9), attempts and probe (B9a)."""
    ACC171 = {**Iteration7.ACC, ("studyTitle", "project name"): {"skos:narrowMatch"}}
    S171 = os.path.join(HERE, "split-1.7.1.tsv")

    def test_accepted_1_7_1_adds_study_title_and_1_7_0_file_unchanged(self):
        self.assertEqual(B.read_accepted(os.path.join(HERE, "accepted-predicates-1.7.1.tsv"), "1.7.1"), self.ACC171)
        self.assertEqual(B.ACCEPTED["1.7.0"], "accepted-predicates-1.7.0.tsv")
        self.assertEqual(B.read_accepted(os.path.join(HERE, "accepted-predicates-1.7.0.tsv"), "1.7.0"), Iteration7.ACC)

    def test_strict_exposure_list_extends_exposure_1_7_0(self):
        self.assertEqual(B.EXPOSURE_STRICT_FOR, {7: "exposure-1.7.1.tsv"})
        half = B.M.read_split(self.S171)
        old = B.read_exposure(os.path.join(HERE, "exposure-1.7.0.tsv"), half)
        new = B.read_exposure(os.path.join(HERE, "exposure-1.7.1.tsv"), half)
        self.assertTrue(all(ks <= new.get(k, set()) for k, ks in old.items()))
        for k in [("dateCollected", "original collection date"), ("contributor", "identified by"),
                  ("contributor", "identifier affiliation"), ("isRelatedTo", "specimen voucher")]:
            self.assertIn("pair", new[k])
        self.assertEqual(new[("dateCollected", "collection date")], {"pair", "predicate"})
        # Fable re-check finding 3 / owner B3c: typed identifiers and ordinary location fields are taught by shape
        for k in [("alternateIdentifier", "specimen id"), ("alternateIdentifier", "tolid"), ("identifier", "specimen id"),
                  ("alternateIdentifier", "gal sample id"), ("identifier", "gal sample id"),
                  ("locationOfOrigin", "geographic location latitude"), ("locationOfOrigin", "geographic location longitude"),
                  ("locationOfOrigin", "geographic location country andor sea"),
                  ("locationOfOrigin", "geographic location region and locality")]:
            self.assertEqual(new[k], {"pair", "predicate"})
        for k in [("isPartOf", "sample derived from"), ("isPartOf", "bio material"), ("sameAs", "sample same as")]:
            self.assertEqual(new[k], {"pair"})

    def test_strict_fixed_set_is_the_derivation(self):
        exps = [os.path.join(HERE, f) for f in ("exposure-1.6.0.tsv", "exposure-1.7.0.tsv", "exposure-1.7.1.tsv")]
        want = B.derive_fixed_heldout(os.path.join(HERE, "split-1.6.0.tsv"), exps, B.ref_predicates("1.7.1"))
        got = B.read_fixed_heldout(os.path.join(HERE, B.FIXED_HELDOUT_171_STRICT))
        self.assertEqual(got, want)
        self.assertEqual(got, {("alternateIdentifier", "sample same as"), ("anatomicalStructure", "organism part"),
                               ("cellType", "culture or strain id"), ("collectionMethod", "sample collection method")})
        self.assertTrue(got < B.read_fixed_heldout(os.path.join(HERE, B.FIXED_HELDOUT_171)))
        half = B.M.read_split(self.S171)
        self.assertEqual(got, {k for k, h in half.items() if h == "heldout"} - {
            k for f in exps[1:] for k, ks in B.read_exposure(f, half).items() if "pair" in ks} - {
            ("locationOfOrigin", "original geographic location latitude"), ("locationOfOrigin", "elevation"),
            ("dateCollected", "collection date")})

    def test_accepted_extras_and_doubtful_files(self):
        rp = B.ref_predicates("1.7.1")
        ext = B.read_pair_list(os.path.join(HERE, B.ACCEPTED_EXTRAS["1.7.1"]), "1.7.1", in_ref=False)
        dbt = B.read_pair_list(os.path.join(HERE, B.DOUBTFUL["1.7.1"]), "1.7.1", in_ref=True)
        self.assertFalse(ext & set(rp))
        self.assertIn(("contributor", "sample coordinator"), ext)
        self.assertIn(("identifier", "tolid"), ext)
        self.assertNotIn(("isRelatedTo", "sample derived from"), ext)      # forbidden: a dedicated property exists
        self.assertNotIn(("maintainer", "collected by"), ext)
        self.assertEqual(dbt, {("cellType", "culture or strain id"), ("sampleType", "organism part"),
                               ("studyID", "project name"), ("alternateIdentifier", "sample same as")})
        self.assertEqual(B.measures_for(6, {"1.7.0": None}), None)

    def test_pair_list_refuses_wrong_side_of_reference(self):
        d = tmpdir(self)
        p = os.path.join(d, "x.tsv")
        with open(p, "w") as f:
            f.write("property\tfield\treason\nsex\tsex\twhy\n")
        with self.assertRaises(ValueError):
            B.read_pair_list(p, "1.7.1", in_ref=False)                     # a reference pair is no extra
        B.read_pair_list(p, "1.7.1", in_ref=True)
        with open(p, "w") as f:
            f.write("property\tfield\treason\nsex\tno such field\twhy\n")
        with self.assertRaises(ValueError):
            B.read_pair_list(p, "1.7.1", in_ref=False)                     # not a checklist field
        with open(p, "w") as f:
            f.write("property\tfield\nsex\tsex\n")
        with self.assertRaises(ValueError):
            B.read_pair_list(p, "1.7.1", in_ref=True)                      # bad header

    def test_split_scores_new_measures(self):
        rp = {("a", "f1"): "skos:exactMatch", ("b", "f2"): "skos:exactMatch", ("c", "f3"): "skos:exactMatch"}
        half = {("a", "f1"): "heldout", ("b", "f2"): "heldout", ("c", "f3"): "train"}
        gp = {("a", "f1"): "skos:exactMatch", ("c", "f3"): "skos:exactMatch", ("x", "f1"): "skos:narrowMatch",
              ("y", "f2"): "skos:narrowMatch"}
        base = B.split_scores(rp, gp, half, exposed={})
        r = B.split_scores(rp, gp, half, exposed={}, exposed_strict={("a", "f1"): {"pair"}},
                           extras={("x", "f1")}, doubtful={("b", "f2")})
        self.assertEqual({k: v for k, v in r.items() if k in base}, base)  # the old fields do not move
        self.assertEqual(r["precision_accepted_extras"], round(2 / 3, 3))
        self.assertEqual(r["n_accepted_extras"], 1)
        self.assertEqual(r["recall_without_doubtful"], 1.0)
        self.assertEqual(r["heldout_unexposed_strict"]["n_ref"], 1)
        self.assertEqual(r["heldout_unexposed_strict"]["recall"], 0.0)

    def test_collect_iteration_7_stores_new_measures(self):
        d = tmpdir(self)
        runs, logs = os.path.join(d, "runs"), os.path.join(d, "logs")
        os.makedirs(os.path.join(runs, "sonnet")); os.makedirs(logs)
        sssom(os.path.join(runs, "sonnet", "r.sssom.tsv"), [("sex", "sex", "skos:exactMatch"),
                                                            ("contributor", "gal", "skos:narrowMatch")])
        with open(os.path.join(logs, "sonnet.jsonl"), "w") as f:
            f.write(json.dumps({"type": "result", "usage": {}}) + "\n")
        with open(os.path.join(logs, "sonnet.meta"), "w") as f:
            f.write("start=100\nend=160\nexit=0\n")
        js = os.path.join(d, "b.json")
        exp = os.path.join(HERE, "exposure-1.7.0.tsv")
        args = ["collect", "--iteration", "7", "--runs", runs, "--logs", logs, "--meta", "--refs", "1.7.1",
                "--split", self.S171, "--exposure", f"1.7.1={exp}", "--json", js, "--agents", "sonnet"]
        self.assertEqual(B.main(args + ["--probe"]), 0)
        data = json.load(open(js))
        self.assertEqual(list(data), ["7-probe"])
        b = data["7-probe"]["sonnet"]["by_ref"]["1.7.1"]
        self.assertEqual((b["precision"], b["precision_accepted_extras"]), (0.5, 1.0))
        self.assertIn("heldout_unexposed_strict", b)
        self.assertIn("recall_without_doubtful", b)
        self.assertEqual(B.main(args), 0)
        self.assertEqual(sorted(json.load(open(js))), ["7", "7-probe"])
        probe1 = json.load(open(js))["7-probe"]
        self.assertEqual(B.main(args + ["--probe", "2"]), 0)               # a second probe: own key, probe 1 kept
        data = json.load(open(js))
        self.assertEqual(sorted(data), ["7", "7-probe", "7-probe-2"])
        self.assertEqual(data["7-probe"], probe1)
        out = os.path.join(d, "t.md")
        self.assertEqual(B.main(["render", "--json", js, "--out", out]), 0)
        md = open(out, encoding="utf-8").read()
        self.assertIn("### Probe, iteration 7 (not iteration results)", md)
        self.assertIn("### Probe 2, iteration 7 (not iteration results)", md)
        self.assertIn("Heldout recall without exposed (strict)", md)

    def test_probe_and_attempt_rules(self):
        self.assertEqual(B.PROBE[7], ["sonnet", "pi-deepseek", "pi-qwen", "pi-qwen-local"])
        self.assertEqual(B.ATTEMPTS[7], {"sonnet": 3, "codex": 3, "codex-astra": 3, "opus": 3, "pi-deepseek": 5,
                                         "pi-qwen": 5, "pi-qwen-local": 5})
        ns = lambda **k: argparse.Namespace(**dict(dict(iteration=7, attempt=1, probe=False, agents=None), **k))
        B.check_plan(ns(attempt=5, agents="pi-qwen,pi-deepseek"))
        B.check_plan(ns(attempt=5, agents="pi-qwen-local,pi-deepseek"))
        B.check_plan(ns(probe=4, agents="sonnet,pi-deepseek,pi-qwen-local"))
        B.check_plan(ns(probe=True, agents="sonnet"))
        B.check_plan(ns(probe=2, agents="sonnet"))
        self.assertEqual([B.it_key(ns(probe=p)) for p in (False, True, 1, 2)], ["7", "7-probe", "7-probe", "7-probe-2"])
        B.check_plan(ns(iteration=5, attempt=9))                           # no plan for iterations 1-6
        for bad in (ns(attempt=4), ns(attempt=4, agents="sonnet"), ns(probe=True, attempt=2, agents="sonnet"),
                    ns(probe=True, agents="codex"), ns(iteration=6, probe=True), ns(attempt=0), ns(attempt=-1),
                    ns(iteration=5, attempt=0), ns(attempt=0, agents="pi-qwen"), ns(probe=0), ns(probe=-1)):
            with self.assertRaises(ValueError):
                B.check_plan(bad)

    def test_like_for_like_1_7_1_overall_and_strict_fixed(self):
        p5 = [("hasPart", "relationship", "skos:broadMatch"), ("contributor", "gal", "skos:narrowMatch"),
              ("contributor", "identified by", "skos:narrowMatch")]
        p6 = [("studyTitle", "project name", "skos:narrowMatch"), ("isRelatedTo", "sample derived from", "skos:narrowMatch")]
        data = {"5": {"codex": Iteration7._e(None, 1, p5, "1.6.1")}, "6": {"codex": Iteration7._e(None, 1, p6, "1.7.0")}}
        md = B.like_for_like_sections(data, ["5", "6"])
        cut = next(n for n, x in enumerate(md) if x.startswith("### Like-for-like against reference 1.7.1"))
        text = "\n".join(md[cut:])
        self.assertIn("### Like-for-like (1.7.1): overall precision and recall", text)
        # it5: 3 pairs, 2 in the reference, contributor -> gal an accepted extra; no doubtful pair found
        self.assertIn("| Codex + gpt-6.2-sol | 5 | 1 | 67 % (2/3) | 100 % (2/2) | 4 % (2/52) | 4 % (2/48) | 7 % (1/15) | 0 % (0/4) |", text)
        self.assertIn("| Codex + gpt-6.2-sol | 6 | 1 | 50 % (1/2) | 50 % (1/2) | 2 % (1/52) | 2 % (1/48) | 0 % (0/15) | 0 % (0/4) |", text)
        self.assertIn("### Like-for-like (1.7.1): fixed never-exposed held-out recall, strict set", text)
        self.assertIn("| Codex + gpt-6.2-sol | 1 | 0 % (0/1) | 100 % (1/1) |", text)   # studyTitle narrowMatch (B6b)

    def test_not_run_by_owner_decision_marked_not_failed(self):
        # pi-qwen ran in iterations 5-6 but not in 7 (NOT_RUN): its it7 cells say so instead of "–" or a missing row
        p = [("hasPart", "relationship", "skos:narrowMatch")]
        e = lambda r: Iteration7._e(None, 1, p, r)
        data = {"6": {"codex": e("1.7.0"), "pi-qwen": e("1.7.0")},
                "7": {"codex": e("1.7.1")}}
        text = "\n".join(B.like_for_like_sections(data, ["6", "7"]))
        mark = "not run in iteration 7 (owner decision)"
        self.assertIn(f"| pi + Qwen 3.8 27B | 1 | 0/15 | {mark} |", text)
        self.assertIn(f"| pi + Qwen 3.8 27B | all ok attempts | 0 % (0/15) | {mark} |", text)
        self.assertIn(f"| pi + Qwen 3.8 27B | 7 | {mark} |", text)          # overall table
        self.assertNotIn("| pi + Qwen 3.8 27B | 1 | 0/15 | – |", text)
        self.assertNotIn("pi + Qwen 3.8 27B FP8", text)                     # pi-qwen-local never ran: no row at all
        att = "\n".join(B.attempt_sections(data, ["6", "7"]))
        self.assertIn(f"### pi + Qwen 3.8 27B, iteration 7, attempts\n\n{mark.capitalize()}.", att)
        self.assertNotIn("Codex + gpt-6.2-sol, iteration 7, attempts\n\nNot run", att)

    def test_render_has_how_to_read_texts(self):
        d = tmpdir(self)
        out = os.path.join(d, "t.md")
        B.main(["render", "--json", os.path.join(HERE, "benchmark.json"), "--out", out])
        md = open(out, encoding="utf-8").read()
        self.assertTrue(md.startswith("# Benchmark tables\n"))
        self.assertIn("How to read these tables:", md.split("\n### ")[0])
        self.assertIn("leave\n  the count (neither right nor wrong)", md)
        block = md.split("### Claude Code + Sonnet, iteration 7, attempts")[1].split("\n| Attempt |")[0]
        self.assertIn("One line per attempt; the last line is mean", block)
        self.assertIn("How to read this table: each figure is pooled over the ok attempts", md)
        self.assertIn("Sonnet, iteration 5, recall 106/156", md)
        probe = md.split("### Probe 3, iteration 7 (not iteration results)")[1].split("\n| Agent |")[0]
        self.assertIn("Columns as in the overall table, for one run each (no pooling).", probe)

    def test_render_real_json_unchanged_before_1_7_1_block(self):
        d = tmpdir(self)
        out = os.path.join(d, "t.md")
        B.main(["render", "--json", os.path.join(HERE, "benchmark.json"), "--out", out])
        mark = "\n### Like-for-like against reference 1.7.1"
        new = open(out, encoding="utf-8").read()
        old = open(os.path.join(HERE, "benchmark_tables.md"), encoding="utf-8").read()
        self.assertEqual(new.split(mark)[0], old.split(mark)[0])
        self.assertIn("overall precision and recall", new.split(mark)[1])


class CodexAstra(unittest.TestCase):
    """codex-astra (Codex + gpt-6.2-astra) was added to iteration 7 after the other agents, with the same inputs."""
    def test_agent_label_and_order(self):
        self.assertEqual(B.AGENTS.index("codex-astra"), B.AGENTS.index("codex") + 1)
        self.assertNotIn("codex-astra", B.COMPARED)     # ran in iteration 7 only: an absent run is skipped, not missing
        self.assertIn("gpt-6.2-astra", B.LABEL["codex-astra"])
        self.assertIn("added after iteration 7", B.LABEL["codex-astra"])

    def test_three_attempts_in_iteration_7(self):
        self.assertEqual(B.ATTEMPTS[7]["codex-astra"], 3)
        ns = lambda **k: argparse.Namespace(**dict(dict(iteration=7, attempt=1, probe=False, agents=None), **k))
        B.check_plan(ns(attempt=3, agents="codex-astra"))
        with self.assertRaises(ValueError):
            B.check_plan(ns(attempt=4, agents="codex-astra"))

    def _tree(self):
        root = make_attempt_tree(self, ["ok"])
        shutil.copytree(os.path.join(root, "runs", "attempt-1", "sonnet"), os.path.join(root, "runs", "attempt-1", "codex-astra"))
        logd = os.path.join(root, "logs", "attempt-1")
        with open(os.path.join(logd, "codex-astra.jsonl"), "w") as f:
            f.write(json.dumps({"type": "thread.started", "thread_id": "tid-astra"}) + "\n")
            f.write(json.dumps({"type": "turn.completed", "usage": {"input_tokens": 7, "output_tokens": 3}}) + "\n")
        shutil.copy(os.path.join(logd, "sonnet.meta"), os.path.join(logd, "codex-astra.meta"))
        home = os.path.join(root, "codex-home")
        os.makedirs(os.path.join(home, "sessions", "2026", "12", "10"))
        with open(os.path.join(home, "sessions", "2026", "12", "10", "rollout-tid-astra.jsonl"), "w") as f:
            for n in (1, 2):
                f.write(json.dumps({"type": "event_msg", "payload": {"type": "token_count", "info": {"n": n}}}) + "\n")
        return root, home

    def test_collect_counts_requests_from_the_codex_session_file(self):
        root, home = self._tree()
        js = os.path.join(root, "b.json")
        p = subprocess.run([sys.executable, "-I", os.path.join(HERE, "benchmark.py"), *collect_args(root, 1, js),
                            "--agents", "codex-astra"], capture_output=True, text=True, cwd=B.C.ROOT,
                           env=dict(os.environ, CODEX_HOME=home))
        self.assertEqual(p.returncode, 0, p.stderr)
        e = json.load(open(js))["4"]["codex-astra"]
        self.assertEqual((e["status"], e["requests"], e["tokens"]["input"]), ("ok", 2, 7))

    def test_absent_codex_astra_is_not_missing(self):
        root = make_attempt_tree(self, ["ok"])
        js = os.path.join(root, "b.json")
        self.assertEqual(run_main(*collect_args(root, 1, js)).returncode, 0)
        self.assertNotIn("codex-astra", json.load(open(js))["4"])

    def test_rendered_right_after_codex(self):
        it = {"codex-astra": {"status": "ok"}, "sonnet": {"status": "ok"}, "codex": {"status": "ok"}, "opus": {}}
        self.assertEqual([ag for ag, _, _ in B.entries(it)], ["sonnet", "codex", "codex-astra", "opus"])


if __name__ == "__main__":
    unittest.main()
