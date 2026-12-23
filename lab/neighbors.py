"""A model that looks at the k closest examples and copies the most common answer."""
import csv

import numpy as np


def load():
    """Return study features and answers, then check features and answers."""
    with open("data/visits.csv", encoding="utf-8") as file:
        rows = np.array([[float(v) for v in row.values()] for row in csv.DictReader(file)])
    return rows[:80, :2], rows[:80, 2], rows[80:, :2], rows[80:, 2]


def predict(X_study, y_study, X_new, k):
    guesses = []
    for new in X_new:
        far = ((X_study - new) ** 2).sum(axis=1)
        closest = y_study[np.argsort(far, kind="stable")[:k]]
        guesses.append(closest.mean() > 0.5)
    return np.array(guesses, dtype=float)


def accuracy(X_study, y_study, X_new, y_new, k):
    return float((predict(X_study, y_study, X_new, k) == y_new).mean())
