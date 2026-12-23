"""Tiny 5 x 5 pictures of three shapes, with some dots flipped by mistake."""
import numpy as np

SHAPES = {"X": "#...#.#.#...#...#.#.#...#", "O": ".###.#...##...##...#.###.", "L": "#....#....#....#....#####"}
NAMES = list(SHAPES)


def make(count, seed):
    dice = np.random.default_rng(seed)
    clean = np.array([[dot == "#" for dot in shape] for shape in SHAPES.values()], dtype=float)
    labels = dice.integers(0, 3, count)
    pictures = clean[labels]
    flipped = dice.random(pictures.shape) < 0.12
    return np.where(flipped, 1 - pictures, pictures), labels


def show(picture):
    return "\n".join("".join("#" if dot else "." for dot in row) for row in picture.reshape(5, 5))
