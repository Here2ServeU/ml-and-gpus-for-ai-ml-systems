"""One pet card, as a computer sees it."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.pets import FEATURES, to_numbers

pet = {"name": "Pepper", "kind": "dog", "age_years": "2", "size": "small", "house_trained": "yes"}
for name, number in zip(FEATURES, to_numbers(pet)):
    print(f"{name:14} {float(number):.1f}")
