import pandas as pd

pos = {"quick", "perfectly", "excellent", "helpful", "love", "early", "great"}
neg = {"poor", "dull", "stopped", "broken", "slow", "unavailable"}

print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")
for _, r in pd.read_csv("experiment_11_prompting_techniques.csv").iterrows():
    role, t, task, txt = r["Role"], r["Technique"], r["Task"], r["Input_Text"]
    base = f"You are a {role}. {task}"
    prompts = {
        "Zero-Shot": f"{base}: {txt}",
        "One-Shot": f"{base}. Example: {r['Example_Input']} -> {r['Example_Output']}. New input: {txt}",
        "Few-Shot": f"{base}. Examples: Excellent service -> Positive; Poor quality -> Negative. New input: {txt}"
    }
    w = set(txt.lower().replace(".", "").replace(",", "").split())
    s = len(w & pos) - len(w & neg)
    res = (("Positive" if s > 0 else "Negative" if s < 0 else "Neutral") if "sentiment" in task.lower() else
           ("High" if "unavailable" in txt.lower() else "Low") if "priority" in task.lower() else
           "Suggested rewrite: Please share the project file at your earliest convenience.")
    print(f"\nID: {r['Example_ID']} | Technique: {t}\nConstructed prompt: {prompts.get(t, f'Act as a {role}. {task}: {txt}')}\nPython demonstration response: {res}")

print("\nDemonstration completed. Responses use predefined Python rules, not a live LLM.")
