"""Makes data/visits.csv: 160 made-up pets, scored 0 to 10 by a visitor. You don't need to run it."""
import numpy as np

dice = np.random.default_rng(58)
friendly, energy = dice.uniform(0, 10, 160).round(1), dice.uniform(0, 10, 160).round(1)
picked = (friendly + 0.5 * energy + dice.normal(0, 2.4, 160) > 7.5).astype(int)
with open("data/visits.csv", "w", encoding="utf-8", newline="\n") as file:
    file.write("friendly,energy,picked\n")
    for row in zip(friendly, energy, picked):
        file.write(",".join(map(str, row)) + "\n")
