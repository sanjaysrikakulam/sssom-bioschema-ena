### Claude Code + Sonnet

| Iteration | Time | Tool calls | Tokens in (cached) / out | Cost | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 min 35 s | 33 | 2.65M (2.54M) / 50.4k | $1.20 | 25 | 100 % | 71 % | 80 % | 0 | 5/5 | 2 | 4 | 0 / 0 |
| 2 | 3 min 53 s | 24 | 1.77M (1.67M) / 33.0k | $0.90 | 22 | 100 % | 63 % | 96 % | 0 | 5/5 | 0 | 0 | 0 / 0 |
| 3 | 4 min 37 s | 20 | 1.51M (1.41M) / 41.8k | $0.95 | 19 | 100 % | 54 % | 84 % | 0 | 5/5 | 0 | 0 | 0 / 0 |

### Codex + gpt-6.2-sol

| Iteration | Time | Tool calls | Tokens in (cached) / out | Cost | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7 min 37 s | 18 | 1.15M (1.08M) / 21.1k | n/a | 25 | 100 % | 71 % | 72 % | 6 | 5/5 | 18 | 9 | 0 / 0 |
| 2 | 8 min 25 s | 23 | 1.64M (1.57M) / 23.4k | n/a | 22 | 100 % | 63 % | 96 % | 0 | 5/5 | 0 | 0 | 0 / 0 |
| 3 | 7 min 45 s | 22 | 1.53M (1.46M) / 21.2k | n/a | 21 | 100 % | 60 % | 95 % | 0 | 5/5 | 0 | 0 | 0 / 0 |

### pi + Qwen 3.8 27B

| Iteration | Time | Tool calls | Tokens in (cached) / out | Cost | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 min 17 s | 104 | 6.29M (6.10M) / 70.0k | n/a | 20 | 85 % | 49 % | 71 % | 0 | 4/5 | 1 | 1 | 0 / 1 |
| 2 | 25 min 02 s | 75 | 4.21M (4.03M) / 127.7k | n/a | 17 | 100 % | 49 % | 100 % | 5 | 5/5 | 2 | 0 | 0 / 0 |
| 3 | 12 min 04 s | 77 | 4.59M (4.43M) / 97.8k | n/a | 19 | 63 % | 34 % | 67 % | 0 | 4/5 | 0 | 0 | 0 / 0 |

### pi + DeepSeek v4.1 flash

| Iteration | Time | Tool calls | Tokens in (cached) / out | Cost | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 34 min 25 s | 65 | 4.60M (4.52M) / 64.1k | n/a | 21 | 95 % | 57 % | 70 % | 0 | 5/5 | 4 | 1 | 0 / 2 |
| 2 | 6 min 11 s | 68 | 4.48M (4.40M) / 74.8k | n/a | 19 | 100 % | 54 % | 100 % | 0 | 5/5 | 0 | 0 | 0 / 0 |
| 3 | 6 min 18 s | 86 | 7.73M (7.64M) / 83.8k | n/a | 18 | 100 % | 51 % | 89 % | 0 | 5/5 | 0 | 0 | 0 / 0 |

### Token usage per model and iteration

Input = all input tokens sent to the model; uncached + cached = input. Reasoning tokens are part of output (Claude Code: thinking tokens). Model requests: see the header of `benchmark.py`; n/a where the log is gone.

| Agent | Iteration | Model requests | Tool calls | Input, uncached | Input, cached | Input, total | Output | of which reasoning | Cost |
|---|---|---|---|---|---|---|---|---|---|
| Claude Code + Sonnet | 1 | 31 | 33 | 109,521 | 2,540,285 | 2,649,806 | 50,364 | 10,201 | $1.20 |
| Claude Code + Sonnet | 2 | 22 | 24 | 99,813 | 1,667,025 | 1,766,838 | 33,034 | 7,182 | $0.90 |
| Claude Code + Sonnet | 3 | 20 | 20 | 97,293 | 1,411,758 | 1,509,051 | 41,811 | 8,895 | $0.95 |
| Codex + gpt-6.2-sol | 1 | 20 | 18 | 67,722 | 1,082,112 | 1,149,834 | 21,148 | 1,881 | n/a |
| Codex + gpt-6.2-sol | 2 | 24 | 23 | 69,322 | 1,568,768 | 1,638,090 | 23,369 | 1,845 | n/a |
| Codex + gpt-6.2-sol | 3 | 24 | 22 | 66,377 | 1,462,272 | 1,528,649 | 21,243 | 1,924 | n/a |
| pi + Qwen 3.8 27B | 1 | n/a | 104 | 192,060 | 6,097,600 | 6,289,660 | 70,046 | 30,075 | n/a |
| pi + Qwen 3.8 27B | 2 | n/a | 75 | 174,907 | 4,032,000 | 4,206,907 | 127,656 | 87,516 | n/a |
| pi + Qwen 3.8 27B | 3 | 64 | 77 | 165,038 | 4,428,800 | 4,593,838 | 97,781 | 52,668 | n/a |
| pi + DeepSeek v4.1 flash | 1 | n/a | 65 | 89,485 | 4,515,456 | 4,604,941 | 64,103 | 30,429 | n/a |
| pi + DeepSeek v4.1 flash | 2 | n/a | 68 | 80,275 | 4,400,384 | 4,480,659 | 74,849 | 46,337 | n/a |
| pi + DeepSeek v4.1 flash | 3 | 75 | 86 | 84,733 | 7,642,368 | 7,727,101 | 83,771 | 43,429 | n/a |

### Iteration 3, all agents

| Agent | Validator errors | Sources decided | ERC000053 fields decided | Checklist pairs (ref 35) | In ref | Same predicate | Not in ref | Core rows (ref 10) |
|---|---|---|---|---|---|---|---|---|
| Claude Code + Sonnet | 0 | 60/60 | 42/42 | 19 | 19 | 16 | 0 | 0 |
| Codex + gpt-6.2-sol | 0 | 60/60 | 42/42 | 21 | 21 | 20 | 0 | 0 |
| pi + Qwen 3.8 27B | 0 | 60/60 | 42/42 | 19 | 12 | 8 | 7 | 0 |
| pi + DeepSeek v4.1 flash | 0 | 60/60 | 42/42 | 18 | 18 | 16 | 0 | 0 |
