"""Tests for the model-request counts in benchmark.py. Run from the repository root:
python3 -I skill-eval/blind-test/test_benchmark.py
"""
import json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import benchmark as B  # noqa: E402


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


if __name__ == "__main__":
    unittest.main()
