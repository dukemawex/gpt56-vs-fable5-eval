# GPT-5.6 vs Claude Fable 5 — Independent Eval

**Author:** Emmanuel Effiom Duke ([duker.me](https://duker.me)) · **Date:** 2026-07-15 · Live results, honest either way.

Neutral harness (mine). Both models called live via OpenRouter; quality blind-judged by a neutral third model (openai/gpt-5.1). Pre-registered methodology in `METHODOLOGY.md`.

## Models
- **GPT-5.6 Sol** (`openai/gpt-5.6-sol`) — $5/$30 per 1M tok
- **Claude Fable 5** (`anthropic/claude-fable-5`) — $10/$50 per 1M tok

## T1 — World Cup winner forecasting
| Model | Quality | Latency p50 | Cost/call | Status |
|---|---|---|---|---|
| gpt-5.6-sol | 9/10 | 30.95s | $0.03631 | answered |
| claude-fable-5 | 8/10 | 21.92s | $0.06121 | answered |

Both produced valid probability distributions with reasoning. GPT-5.6 Sol edged it on the rubric **and** cost ~40% less.

## T2 — Parameter decomposition (technical AI reasoning)
| Model | Quality | Latency p50 | Cost/call | Status |
|---|---|---|---|---|
| gpt-5.6-sol | 9/10 | 29.53s | $0.03375 | answered |
| claude-fable-5 | 0/10 | 4.72s | $0.00126 | ⚠️ refused |

**Key finding:** Claude Fable 5 **refused / returned empty** on the parameter-decomposition task. This matches Anthropic's documented safeguard: Fable 5 deliberately limits assistance on frontier-LLM-development topics (parameter decomposition of frontier models falls in scope). This is a *policy* outcome, not a capability failure — but it means **Fable 5 is unsuitable for interpretability/mech-interp research work**, while GPT-5.6 Sol handled it cleanly (9/10).

## Verdict
- **Forecasting / general reasoning:** near-tie; GPT-5.6 Sol wins on cost.
- **AI-safety / interpretability research:** GPT-5.6 Sol only — Fable 5's safeguard blocks the task.
- Overall for a researcher's mixed workload (like the author's), **GPT-5.6 Sol is the more practical default**; Fable 5's premium price + safeguard scope narrow its fit.

## Reproduce
`python harness/run_eval.py` (needs an OpenRouter key). Raw outputs in `results/results.json`.

## License
MIT © 2026 Emmanuel Duke
