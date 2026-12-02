import pandas as pd

df = pd.read_csv("experiment_10_prompt_evaluation.csv")

rules = {
    "Role": ["act as", "you are"],
    "Context": ["student", "manager", "college", "project", "report"],
    "Clear task": ["explain", "draft", "review", "summarize", "compare"],
    "Constraints": ["words", "bullet", "under", "three", "five"],
    "Output format": ["table", "subject", "bullet points", "example"]
}

def evaluate(text):
    matched = [k for k, words in rules.items() if any(w in str(text).lower() for w in words)]
    return len(matched), ", ".join(matched)

for _, r in df.iterrows():
    ws, _ = evaluate(r["Weak_Prompt"])
    is_, feats = evaluate(r["Improved_Prompt"])
    print(f"{r['Prompt_ID']} | {r['Task']} -> Weak: {ws}/5 | Improved: {is_}/5 | Features: {feats} | {'Improved' if is_ > ws else 'Needs review'}")

df["Weak_Score"] = df["Weak_Prompt"].apply(lambda x: evaluate(x)[0])
df["Improved_Score"] = df["Improved_Prompt"].apply(lambda x: evaluate(x)[0])

print(f"\nAvg Weak: {df['Weak_Score'].mean():.2f} | Avg Improved: {df['Improved_Score'].mean():.2f}")
 