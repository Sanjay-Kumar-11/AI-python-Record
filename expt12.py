from pathlib import Path
import pandas as pd

df = pd.read_csv("experiment_12_technical_generation.csv")
out = Path("generated_technical_content")
out.mkdir(exist_ok=True)

templates = {
    "CSV Data Analysis": (
        'import pandas as pd\ndef column_average(f, c):\n    d ='
        ' pd.read_csv(f)\n    if c not in d: raise ValueError("Column not'
        ' found")\n    v = pd.to_numeric(d[c], errors="coerce").dropna()\n   '
        ' if v.empty: raise ValueError("No numeric values available")\n   '
        " return round(v.mean(), 2)"
    ),
    "Temperature Conversion": (
        "def celsius_to_fahrenheit(c):\n    if not isinstance(c, (int, float)):"
        ' raise TypeError("Temperature must be numeric")\n    return round((c'
        " * 9/5) + 32, 2)"
    ),
    "Password Validation": (
        'def check_password(p):\n    c = {"Minimum 8 characters": len(p)>=8,'
        ' "Uppercase": any(x.isupper() for x in p), "Lowercase":'
        ' any(x.islower() for x in p), "Digit": any(x.isdigit() for x in p),'
        ' "Special character": any(not x.isalnum() for x in p)}\n    for k, v'
        ' in c.items(): print(k, ":", "Pass" if v else "Fail")\n    return'
        " all(c.values())"
    ),
    "List Statistics": (
        'def list_statistics(v):\n    if not v: raise ValueError("List cannot be'
        ' empty")\n    return {"minimum": min(v), "maximum": max(v), "range":'
        " max(v)-min(v)}"
    ),
    "Text Analysis": (
        "import string\ndef analyze_text(t):\n    w ="
        ' t.translate(str.maketrans("","",string.punctuation)).lower().split()\n'
        '    return {"total_words": len(w), "unique_words": len(set(w))}'
    ),
}

print("----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----")
for _, r in df.iterrows():
  s = r["Task_ID"].lower()
  exp = (
      f"Topic: {r['Topic']}\nAudience: {r['Audience']}\nTask:"
      f" {r['Task_Description']}\nRequirements: {r['Requirements']}\nApproach:"
      " validate inputs, process data and present a clear result."
  )
  (out / f"{s}.py").write_text(templates[r["Topic"]], encoding="utf-8")
  (out / f"{s}_notes.txt").write_text(exp, encoding="utf-8")
  print(
      f"\nTask ID: {r['Task_ID']} | Topic:"
      f" {r['Topic']}\n{exp}\nSaved: {s}.py and {s}_notes.txt"
  )

print(
    f"\nTotal generated files: {len(list(out.iterdir()))}\nTemplate-based"
    " generation completed. No external LLM is called."
)
