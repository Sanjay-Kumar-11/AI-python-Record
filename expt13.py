import csv, re

with open("experiment_13_study_materials.csv") as f:
  rows = list(csv.DictReader(f))

words = lambda t: set(re.findall(r"[a-zA-Z]+", str(t).lower()))
score_of = lambda r, q: len(
    q
    & words(
        f"{r['Topic']} {r['Concept']} {r['Explanation']} {r['Keywords']}"
    )
) / max(len(q), 1)

print("Available concepts:", ", ".join(r["Concept"] for r in rows))
q = words(input("\nEnter a topic or concept to study: "))

best = max(rows, key=lambda r: score_of(r, q))
score = score_of(best, q)

if score == 0:
  print("No matching material found. Try another concept.")
else:
  print(
      f"\n- PERSONALIZED STUDY NOTES -\nTopic : {best['Topic']}\nConcept :"
      f" {best['Concept']}\nExplanation : {best['Explanation']}\nMatch score"
      f" : {round(score * 100, 2)} %"
  )
  print(
      f"\n- QUICK QUIZ -----\nQuestion : {best['Quiz_Question']}\nDifficulty"
      f" : {best['Difficulty']}\nAnswer : {best['Answer']}"
  )

print(
    "\nStudy assistant session completed.\nNote: Matching is based on CSV"
    " keyword overlap, not a live Generative AI model."
)
