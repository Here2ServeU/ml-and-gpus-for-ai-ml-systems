"""Catch a model that memorizes. Then pick a better one with the validation set."""
import json
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.neighbors import accuracy, load

X, y, X_check, y_check = load()


def scores(k):
    studied = accuracy(X, y, X, y, k)
    # Gap 1: score the same model on the pets it has not studied.
    new = accuracy(X, y, X_check, y_check, k)
    # Gap 2: the gap is the studied score minus the new score.
    return {"k": k, "studied": round(studied, 3), "new": round(new, 3), "gap": round(studied - new, 3)}


table = [scores(k) for k in (1, 3, 5, 9, 15, 31, 79)]
overfit = table[0]
# Gap 3: choose the row with the best score. Which score is fair to choose by?
best = max(table, key=lambda row: row["new"])

with open("my-work/gap.json", "w", encoding="utf-8") as file:
    json.dump({"overfit": overfit, "best": best}, file, indent=2)
for row in table:
    print(f"k={row['k']:2}  studied {row['studied']:.0%}  new {row['new']:.0%}  gap {row['gap'] * 100:.0f} points")
print(f"best: k={best['k']}")
