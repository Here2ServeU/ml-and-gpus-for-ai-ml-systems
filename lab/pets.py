"""Reads data/pets.csv and turns each pet card into numbers."""
import csv

import numpy as np

FEATURES = ["age", "is a dog", "is a cat", "is small", "is large", "house-trained", "always 1"]


def to_numbers(pet):
    """One pet card in, seven numbers out. The last one is always 1, so the model has a starting point."""
    return [float(pet["age_years"]) / 20, pet["kind"] == "dog", pet["kind"] == "cat", pet["size"] == "small",
            pet["size"] == "large", pet["house_trained"] == "yes", 1]


def load(path="data/pets.csv"):
    """Return the features and the labels, for every pet with an age."""
    with open(path, encoding="utf-8") as file:
        pets = [pet for pet in csv.DictReader(file) if pet["age_years"]]
    X = np.array([to_numbers(pet) for pet in pets], dtype=float)
    y = np.array([pet["adopted_soon"] in ("1", "yes", "True") for pet in pets], dtype=float)
    return X, y


def split(X, y, seed=42):
    """Shuffle, then keep 1 pet in 5 hidden for the check."""
    order = np.random.default_rng(seed).permutation(len(y))
    cut = len(y) // 5
    return X[order[cut:]], y[order[cut:]], X[order[:cut]], y[order[:cut]]


def f1(truth, guesses):
    """0 is useless, and 1 is perfect. You met it in Python for AI/ML Systems."""
    hits = ((guesses == 1) & (truth == 1)).sum()
    total = (guesses == 1).sum() + (truth == 1).sum()
    return float(2 * hits / total) if total else 0.0
