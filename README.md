# GPT-5.6 vs Claude Fable 5 — Independent Evaluation

An independent, pre-registered head-to-head of **OpenAI GPT-5.6 Sol** and **Anthropic Claude Fable 5**, measuring **quality + latency + cost** on two tasks: World Cup winner forecasting and parameter-decomposition technical reasoning.

Neutral harness, blind LLM-judging, honest results. See `METHODOLOGY.md` (pre-registered) and `RESULTS.md` (findings).

**Headline:** near-tie on forecasting (GPT-5.6 cheaper); on the interpretability task, Claude Fable 5's documented safeguard causes a refusal, so GPT-5.6 Sol is the only viable option for mech-interp research work.

## Run
```bash
pip install requests
export OPENROUTER_API_KEY=sk-or-...
python harness/run_eval.py
```

Author: Emmanuel Effiom Duke · [duker.me](https://duker.me) · [github.com/dukemawex](https://github.com/dukemawex)
