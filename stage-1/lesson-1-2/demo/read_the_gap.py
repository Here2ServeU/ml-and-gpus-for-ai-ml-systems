"""Both scores, for simpler and simpler models."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.neighbors import accuracy, load

X, y, X_check, y_check = load()
print(" k  studied  new   gap")
for k in (1, 3, 9, 15, 79):
    studied, new = accuracy(X, y, X, y, k), accuracy(X, y, X_check, y_check, k)
    print(f"{k:2}  {studied:5.0%}   {new:4.0%}  {(studied - new) * 100:3.0f} points")
