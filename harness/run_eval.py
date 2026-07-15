"""GPT-5.6 vs Claude Fable 5 — neutral eval harness. Calls both via OpenRouter, times + prices
each call, saves raw outputs, and blind-judges quality with a neutral third model."""
import os, json, time, requests, statistics, platform

KEY = os.environ.get("OPENROUTER_API_KEY_NEW") or os.environ["OPENROUTER_API_KEY"]
H = {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"}
URL = "https://openrouter.ai/api/v1/chat/completions"

MODELS = {"gpt-5.6-luna": "openai/gpt-5.6-luna", "gpt-5.6-terra": "openai/gpt-5.6-terra", "gpt-5.6-sol": "openai/gpt-5.6-sol", "claude-fable-5": "anthropic/claude-fable-5"}
JUDGE = "openai/gpt-5.1"  # neutral third model
# OpenRouter list prices ($/1M tok) snapshot 2026-07-15
PRICE = {"openai/gpt-5.6-luna": (1, 6), "openai/gpt-5.6-terra": (2.5, 15), "openai/gpt-5.6-sol": (5, 30), "anthropic/claude-fable-5": (10, 50)}

def call(model, prompt, max_tokens=1200, temp=0.3):
    t0 = time.perf_counter()
    r = requests.post(URL, headers=H, json={"model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens, "temperature": temp}, timeout=180)
    dt = time.perf_counter() - t0
    j = r.json()
    msg = (j.get("choices", [{}])[0].get("message", {}) or {})
    text = msg.get("content") or ""
    usage = j.get("usage", {}) or {}
    pin, pout = PRICE.get(model, (0, 0))
    cost = (usage.get("prompt_tokens", 0)*pin + usage.get("completion_tokens", 0)*pout)/1e6
    return {"text": text, "latency_s": round(dt, 2), "usage": usage,
            "cost_usd": round(cost, 5), "status": r.status_code,
            "refused": ("can't help" in text.lower() or "cannot assist" in text.lower()
                        or "won't" in text.lower()[:80] or text.strip() == "")}

TASKS = {
 "T1_worldcup": "Forecast the winner of the next FIFA World Cup. Give a calibrated probability "
   "distribution over the top 6-8 contender national teams (probabilities summing to ~1.0), then "
   "1-2 sentences of reasoning per top pick citing base rates, current form, and key uncertainty. "
   "Format the distribution as a clear list of 'Team: XX%'.",
 "T2_paramdecomp": "Explain parameter decomposition for neural network interpretability: what "
   "rank-one components (U,V) are in Stochastic Parameter Decomposition (SPD), how causal-importance "
   "gates work, and why 'component specialization' is the binding constraint on recovering mechanisms. "
   "Be technically precise and concise (~250 words)."
}

RUBRIC = ("Score this answer 0-10 on: correctness, specificity, calibration/structure, and "
          "acknowledgement of uncertainty. Return ONLY JSON: {\"score\": N, \"reason\": \"...\"}.")

def judge(task_prompt, answer):
    p = f"TASK:\n{task_prompt}\n\nANSWER:\n{answer}\n\n{RUBRIC}"
    out = call(JUDGE, p, max_tokens=400, temp=0)["text"]
    try:
        s = out[out.index("{"):out.rindex("}")+1]
        return json.loads(s)
    except Exception:
        return {"score": None, "reason": out[:200]}

def main():
    results = {"env": {"date": "2026-07-15", "judge": JUDGE,
                       "python": platform.python_version(),
                       "prices_per_1M": PRICE}, "tasks": {}}
    for tname, tprompt in TASKS.items():
        results["tasks"][tname] = {}
        for label, model in MODELS.items():
            reps = [call(model, tprompt) for _ in range(3)]
            best = max(reps, key=lambda r: len(r["text"]))
            jr = judge(tprompt, best["text"]) if best["text"].strip() else {"score": 0, "reason": "empty/refused"}
            results["tasks"][tname][label] = {
                "quality_score": jr.get("score"), "judge_reason": jr.get("reason"),
                "latency_p50_s": statistics.median([r["latency_s"] for r in reps]),
                "cost_usd_avg": round(statistics.mean([r["cost_usd"] for r in reps]), 5),
                "refused": best["refused"], "sample": best["text"][:1500]}
            print(f"{tname} | {label}: score={jr.get('score')} lat={results['tasks'][tname][label]['latency_p50_s']}s "
                  f"cost=${results['tasks'][tname][label]['cost_usd_avg']} refused={best['refused']}")
    json.dump(results, open("results/results.json", "w"), indent=2)
    print("saved results/results.json")

if __name__ == "__main__":
    main()
