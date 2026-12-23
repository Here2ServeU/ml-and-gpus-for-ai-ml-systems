"""A model that copies its closest example."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.neighbors import accuracy, load

X, y, X_check, y_check = load()
print(f"on examples it studied: {accuracy(X, y, X, y, k=1):.0%}")
print(f"on new examples:        {accuracy(X, y, X_check, y_check, k=1):.0%}")
