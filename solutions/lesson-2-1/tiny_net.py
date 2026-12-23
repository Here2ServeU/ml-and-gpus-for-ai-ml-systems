"""A tiny neural network: 25 dots in, 8 helpers in the middle, 3 shapes out."""
import sys; sys.path.insert(0, ".")  # find the lab folder

import numpy as np

from lab.pictures import make

RATE, EPOCHS = 0.5, 200


def forward(net, X):
    """Run the pictures through both layers. Return the middle row, and a chance for each shape."""
    # Gap 1: layer 1 multiplies the pictures by its weights (net["w1"]), then adds net["b1"]. Use @ to multiply.
    middle = np.maximum(X @ net["w1"] + net["b1"], 0)
    scores = middle @ net["w2"] + net["b2"]
    powers = np.exp(scores - scores.max(axis=1, keepdims=True))
    return middle, powers / powers.sum(axis=1, keepdims=True)


def train(X, y):
    dice = np.random.default_rng(0)
    net = {"w1": dice.normal(0, 0.3, (25, 8)), "b1": np.zeros(8), "w2": dice.normal(0, 0.3, (8, 3)), "b2": np.zeros(3)}
    for epoch in range(EPOCHS):
        middle, chances = forward(net, X)
        error = chances.copy()
        error[np.arange(len(y)), y] -= 1  # how wrong is each chance?
        error /= len(y)
        back = (error @ net["w2"].T) * (middle > 0)  # send the error back to the first layer
        push = {"w1": X.T @ back, "b1": back.sum(axis=0), "w2": middle.T @ error, "b2": error.sum(axis=0)}
        for name in net:
            # Gap 2: move every weight a small step against its push. The step size is RATE.
            net[name] = net[name] - RATE * push[name]
        if epoch % 50 == 0 or epoch == EPOCHS - 1:
            loss = -np.log(chances[np.arange(len(y)), y]).mean()
            print(f"epoch {epoch:3}  loss {loss:.2f}")
    return net


if __name__ == "__main__":
    X, y = make(300, seed=1)
    X_check, y_check = make(100, seed=2)
    net = train(X, y)
    # Gap 3: the guess is the shape with the highest chance. Compare the guesses with y_check.
    _, chances = forward(net, X_check)
    score = float((chances.argmax(axis=1) == y_check).mean())
    np.savez("my-work/net.npz", **net)
    print(f"right on new pictures: {score:.0%}")
