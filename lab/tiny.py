"""One training step for a tiny network, with momentum. Lesson 3.1 uses it, so you can think about saving."""
import numpy as np


def start(seed=0):
    """New weights, no speed yet, step 0."""
    dice = np.random.default_rng(seed)
    weights = dice.normal(0, 0.1, (25, 3))
    return {"weights": weights, "speed": np.zeros_like(weights), "step": 0}


def chances(weights, X):
    scores = X @ weights
    powers = np.exp(scores - scores.max(axis=1, keepdims=True))
    return powers / powers.sum(axis=1, keepdims=True)


def train_step(state, X, y):
    """Move the weights a little. The speed is the optimizer's memory of earlier steps."""
    error = chances(state["weights"], X)
    error[np.arange(len(y)), y] -= 1
    speed = 0.9 * state["speed"] - 0.02 * (X.T @ error) / len(y)
    return {"weights": state["weights"] + speed, "speed": speed, "step": int(state["step"]) + 1}


def score(state, X, y):
    return float((chances(state["weights"], X).argmax(axis=1) == y).mean())
