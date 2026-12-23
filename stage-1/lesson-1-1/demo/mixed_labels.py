"""Learn from 6 made-up fruits. Then set MIX = True, and run it again."""
MIX = False
weights = [120, 130, 150, 900, 1100, 1000]  # grams
labels = ["apple", "apple", "apple", "melon", "melon", "melon"]
if MIX:
    labels = ["melon", "apple", "melon", "apple", "melon", "apple"]  # the answers are in the wrong order


def guess(grams):
    average = {name: sum(w for w, l in zip(weights, labels) if l == name) / labels.count(name) for name in set(labels)}
    return min(sorted(average), key=lambda name: abs(average[name] - grams))


tests = {140: "apple", 125: "apple", 950: "melon", 1050: "melon", 500: "apple", 700: "melon"}
print("right:", sum(guess(grams) == name for grams, name in tests.items()), "of", len(tests))
