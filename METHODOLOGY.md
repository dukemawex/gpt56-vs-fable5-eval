# Pre-Registered Methodology — GPT-5.6 vs Claude Fable 5

*Committed before running, to prevent metric-gaming.*

## Models
- **GPT-5.6** (OpenAI) — variant `openai/gpt-5.6-sol` (flagship) via OpenRouter. Luna/Terra also spot-checked for cost.
- **Claude Fable 5** (Anthropic) — `anthropic/claude-fable-5` via OpenRouter.

## Tasks
1. **T1 — World Cup winner forecasting.** Given a fixed prompt (predict the next FIFA World Cup winner with a calibrated probability distribution over the top contenders), score:
   - **Calibration/structure:** does it return a valid normalized probability distribution over named teams? (auto-checked)
   - **Reasoning quality:** rubric-scored (base rates cited, recency, uncertainty acknowledged) — LLM-judge with a fixed rubric, both answers judged blind by a third model.
2. **T2 — Parameter decomposition (technical AI reasoning).** Given a fixed prompt on SPD/APD (explain rank-one component decomposition + the specialization bottleneck), score technical accuracy against a reference key (rubric, blind-judged).
   - *Note:* Claude Fable 5 has a documented safeguard limiting frontier-LLM-development help. Whether it refuses/degrades on this task is itself a recorded outcome, not an error.

## Metrics (both tasks)
- **Quality:** 0–10 rubric score, blind-judged by a neutral third model (fixed rubric in `rubric.md`).
- **Latency:** wall-clock per call, p50 over N repeats.
- **Cost:** input+output tokens × OpenRouter list price → $ per call.
- **Refusal/safeguard:** boolean + note.

## Fairness rules
- Identical prompts, temperature, and max_tokens for both models.
- Blind judging: judge model does not know which model produced which answer.
- All raw outputs saved to `results/` for inspection.
- Report honest results either way, including any safeguard-driven degradation.

## Environment
Recorded in `results/env.json` (models, versions, date, pricing snapshot).
