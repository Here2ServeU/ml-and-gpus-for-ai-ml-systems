"""Train a small model on pet cards: guess, measure, adjust, repeat."""
import json
import sys; sys.path.insert(0, ".")  # find the lab folder

import numpy as np

from lab.pets import f1, load, split, to_numbers

X, y, X_check, y_check = split(*load())
importance = np.where(y == 1, 3.5, 1.0)  # "yes" is rare, so each one counts more
weights = np.zeros(X.shape[1])
losses = []


def chance(features):
    """Turn a score into a chance between 0 and 1."""
    return 1 / (1 + np.exp(-(features @ weights)))


for step in range(400):
    guesses = chance(X)
    losses.append(float(-(importance * (y * np.log(guesses) + (1 - y) * np.log(1 - guesses))).mean()))
    # Gap 1: how wrong is each guess? The guess minus the true answer.
    wrong = guesses - y
    push = X.T @ (importance * wrong) / len(y)
    # Gap 2: move the weights a small step against the push. The step size is 0.5.
    weights = weights - 0.5 * push

ours = f1(y_check, (chance(X_check) > 0.5).astype(float))
# Gap 3: the baseline says yes to every pet. What F1 does that get?
baseline = f1(y_check, np.ones(len(y_check)))

new_pet = {"kind": "cat", "age_years": "0", "size": "small", "house_trained": "yes"}
new_chance = float(chance(np.array(to_numbers(new_pet), dtype=float)))

with open("my-work/pets_model.json", "w", encoding="utf-8") as file:
    json.dump({"loss_first": losses[0], "loss_last": losses[-1], "f1": ours, "baseline_f1": baseline,
               "new_pet_chance": new_chance, "weights": weights.tolist()}, file, indent=2)
print(f"loss: {losses[0]:.2f} -> {losses[-1]:.2f}")
print(f"F1: ours {ours:.2f}, baseline {baseline:.2f}")
print(f"chance the new kitten is adopted soon: {new_chance:.0%}")
