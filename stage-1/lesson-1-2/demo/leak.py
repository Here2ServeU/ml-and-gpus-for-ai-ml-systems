"""One column gives the answer away. Set USE_LEAK to False, and run it again."""
import sys; sys.path.insert(0, ".")  # find the lab folder

import numpy as np

from lab.neighbors import accuracy, load

USE_LEAK = True
X, y, X_check, y_check = load()
if USE_LEAK:  # "goodbye party booked" is only filled in after a pet is picked
    X, X_check = np.column_stack([X, y * 100]), np.column_stack([X_check, y_check * 100])
print(f"on new examples: {accuracy(X, y, X_check, y_check, k=9):.0%}")
