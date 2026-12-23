"""200,000 small sums, one at a time and then all together. Same computer, same answer."""
import time

import numpy as np

a, b = np.arange(200_000) % 10, np.arange(200_000) % 7

start = time.perf_counter()
one_by_one = 0
for x, y in zip(a.tolist(), b.tolist()):
    one_by_one += x * y
slow = time.perf_counter() - start

start = time.perf_counter()
together = int((a * b).sum())
fast = time.perf_counter() - start

print("same answer:", one_by_one == together)
print("faster together:", fast < slow)
