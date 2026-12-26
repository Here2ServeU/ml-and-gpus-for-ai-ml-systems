"""The three shapes the network will learn."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.pictures import NAMES, make, show

pictures, labels = make(3, seed=91)
for picture, label in zip(pictures, labels):
    print(f"this is {NAMES[label]}\n{show(picture)}\n")
