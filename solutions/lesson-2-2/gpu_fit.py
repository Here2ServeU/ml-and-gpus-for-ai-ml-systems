"""Which models fit on which GPUs? No GPU needed."""
import json

WORKING_SPACE = 1.2  # the model's numbers, plus about 20% to work with

models = json.load(open("data/models.json", encoding="utf-8"))
gpus = json.load(open("data/gpus.json", encoding="utf-8"))


def needs_gb(model):
    # Gap 1: billions of numbers x bytes for each number x the working space.
    return model["billions"] * model["bytes"] * WORKING_SPACE


fits = {}
for model in models:
    # Gap 2: keep the name of each GPU that has enough memory.
    fits[model["name"]] = [name for name, gb in gpus.items() if needs_gb(model) <= gb]

with open("my-work/fits.json", "w", encoding="utf-8") as file:
    json.dump(fits, file, indent=2)
for model in models:
    print(f"{model['name']:16} needs {needs_gb(model):6.1f} GB  fits: {', '.join(fits[model['name']]) or 'none of these'}")
