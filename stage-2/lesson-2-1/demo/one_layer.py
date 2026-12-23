"""What one layer does: multiply, add, and pass it on."""
import numpy as np

ears_nose_tail = np.array([1.0, 0.0, 1.0])  # pointy ears, no long nose, a thin tail
weights = np.array([[2.0, -1.0], [-3.0, 3.0], [1.0, 0.5]])  # one column for cat, one for dog

scores = ears_nose_tail @ weights
print("cat score: 1x2 + 0x-3 + 1x1   =", scores[0])
print("dog score: 1x-1 + 0x3 + 1x0.5 =", scores[1])
print("passes on:", np.maximum(scores, 0), "(anything below zero becomes 0)")
