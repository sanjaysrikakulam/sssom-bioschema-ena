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

### Iteration 3, all agents

| Agent | Validator errors | Sources decided | ERC000053 fields decided | Checklist pairs (ref 35) | In ref | Same predicate | Not in ref | Core rows (ref 10) |
|---|---|---|---|---|---|---|---|---|
| Claude Code + Sonnet | 0 | 60/60 | 42/42 | 19 | 19 | 16 | 0 | 0 |
| Codex + gpt-6.2-sol | 0 | 60/60 | 42/42 | 21 | 21 | 20 | 0 | 0 |
| pi + Qwen 3.8 27B | 0 | 60/60 | 42/42 | 19 | 12 | 8 | 7 | 0 |
| pi + DeepSeek v4.1 flash | 0 | 60/60 | 42/42 | 18 | 18 | 16 | 0 | 0 |
