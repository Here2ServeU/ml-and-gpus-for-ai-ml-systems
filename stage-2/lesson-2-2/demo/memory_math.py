"""How much memory do a model's numbers need?"""
for name, billions, size in [("7 billion, 2 bytes each", 7, 2), ("7 billion, 4 bits each", 7, 0.5)]:
    print(f"{name}: {billions} x {size} = {billions * size} GB, plus about 20% working space = {billions * size * 1.2:.1f} GB")
