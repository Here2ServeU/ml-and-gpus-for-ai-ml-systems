"""Scores the learner's own files. Each check returns 3 (passed, hint) pairs. It never shows the answer."""
import json
import re

import numpy as np

from lab.base import probe, read_json, run, throwaway, why

NEXT = "MLOps for AI/ML Systems"


def check_train(work):
    from lab.pets import f1, load, split
    with throwaway(work) as folder:
        done = run(["my-work/train_pets.py"], folder)
        found = read_json(folder / "my-work/pets_model.json") or {}
        _, _, X, y = split(*load(folder / "data/pets.csv"))
    weights = np.array(found.get("weights", []))
    real = f1(y, ((X @ weights) > 0).astype(float)) if weights.shape == (7,) and np.isfinite(weights).all() else 0
    always_yes = f1(y, np.ones(len(y)))
    return [
        (found.get("loss_last", 9) < found.get("loss_first", 0) - 0.05,
         f"The loss should go down as it trains. Check how you measure wrong, and which way the weights move.{why(done)}"),
        (abs(found.get("baseline_f1", 0) - always_yes) < 0.001, f"The baseline says yes to every pet. Score a list of all ones.{why(done)}"),
        (real > always_yes + 0.03 and abs(real - found.get("f1", 0)) < 0.001 and 0.5 < found.get("new_pet_chance", 0) < 1,
         f"I scored your saved weights on the hidden pets. They should beat the baseline.{why(done)}"),
    ]


def check_gap(work):
    from lab.neighbors import accuracy, load
    with throwaway(work) as folder:
        done = run(["my-work/fix_overfit.py"], folder)
        found = read_json(folder / "my-work/gap.json") or {}
    over, best = found.get("overfit", {}), found.get("best", {})
    X, y, X_check, y_check = load()
    real = {k: round(accuracy(X, y, X_check, y_check, k), 3) for k in (1, 3, 5, 9, 15, 31, 79)}
    return [
        (over.get("studied") == 1 and over.get("new") == real[1], f"The k=1 model should score 100% on what it studied, and less on new pets.{why(done)}"),
        (over.get("gap", 0) > 0.1 and 0 <= best.get("gap", 9) < over["gap"] / 2, f"The gap is studied minus new. The fix should cut it by more than half.{why(done)}"),
        (best.get("k") != 1 and best.get("new") == max(real.values()), f"Choose with the score on new pets. The studied score rewards memorizing.{why(done)}"),
    ]


NET = """
import numpy as np
from tiny_net import forward
from lab.pictures import make
net = dict(np.load("my-work/net.npz"))
X, y = make(400, seed=99)
middle, chances = forward(net, X)
hand = np.maximum(X @ net["w1"] + net["b1"], 0)
print(json.dumps({"score": float((chances.argmax(axis=1) == y).mean()), "middle": bool(np.allclose(middle, hand)),
                  "sums": bool(np.allclose(chances.sum(axis=1), 1))}))
"""


def check_net(work):
    with throwaway(work) as folder:
        done = run(["my-work/tiny_net.py"], folder)
        seen, _ = probe(folder, NET)
    seen = seen or {"score": 0, "middle": False, "sums": False}
    said = re.search(r"right on new pictures: (\d+)%", done.stdout)
    return [
        (seen["middle"] and seen["sums"], f"Layer 1 should multiply the pictures by w1, then add b1.{why(done)}"),
        (seen["score"] >= 0.9, f"I showed your saved network 400 new pictures. It got {seen['score']:.0%} right. The target is 90%.{why(done)}"),
        (bool(said) and 90 <= int(said.group(1)) <= 100, f"Your script should print its score on the new pictures, and it should be 90% or more.{why(done)}"),
    ]


def check_fit(work):
    def answers(folder):
        models, gpus = read_json(folder / "data/models.json"), read_json(folder / "data/gpus.json")
        return {m["name"]: [g for g, gb in gpus.items() if m["billions"] * m["bytes"] * 1.2 <= gb] for m in models}
    with throwaway(work) as folder:
        done = run(["my-work/gpu_fit.py"], folder)
        found, want = read_json(folder / "my-work/fits.json"), answers(folder)
        (folder / "data/models.json").write_text(json.dumps([{"name": "a", "billions": 13, "bytes": 2}, {"name": "b", "billions": 13, "bytes": 1}]))
        (folder / "data/gpus.json").write_text(json.dumps({"16": 16, "28": 28, "48": 48}))
        (folder / "my-work/fits.json").unlink(missing_ok=True)
        run(["my-work/gpu_fit.py"], folder)
        other, other_want = read_json(folder / "my-work/fits.json"), answers(folder)
    found = found or {}
    wrong = [name for name in want if found.get(name) != want[name]]
    return [
        (len(found) == 5 and "large-70b" not in wrong, f"Work out all five models. Start with the largest one.{why(done)}"),
        (not wrong, f"Look again at {', '.join(wrong)}. Did you add the working space?{why(done)}"),
        (other == other_want, f"I tried other models and GPUs, and the answers were off.{why(done)}"),
    ]


RESUMED = """
import numpy as np
from lab.pictures import make
from lab.tiny import score, start, train_step
X, y = make(300, seed=1)
state = start()
for _ in range(120):
    state = train_step(state, X, y)
mine = np.load("my-work/final.npz")["weights"]
print(json.dumps({"same": bool(np.allclose(mine, state["weights"])), "score": score({"weights": mine}, *make(400, seed=99))}))
"""


def check_resume(work):
    with throwaway(work) as folder:
        for name in ("checkpoint.npz", "final.npz"):
            (folder / "my-work" / name).unlink(missing_ok=True)
        cut = run(["my-work/resume_train.py", "--stop-at", "70"], folder)
        saved = (folder / "my-work/checkpoint.npz").exists()
        done = run(["my-work/resume_train.py"], folder)
        seen, _ = probe(folder, RESUMED)
        job = read_json(folder / "data/machines.json")
    seen = seen or {"same": False, "score": 0}
    good = [m for m in job["machines"] if m["gpu_gb"] >= job["needs_gpu_gb"] and m["hours"] <= job["deadline_hours"]]
    pick = min(good, key=lambda m: m["hours"] * m["dollars_per_hour"])
    plan = dict(re.findall(r"^- (.+?): (.+)$", (work / "machine_plan.md").read_text(encoding="utf-8"), re.M))

    def number(name):
        text = re.sub(r"[^\d.]", "", plan.get(name, "").split()[0] if plan.get(name) else "")
        return float(text) if re.fullmatch(r"\d+(\.\d+)?", text) else -1
    planned = pick["name"] in plan.get("Machine", "") and number("Hours") == pick["hours"] \
        and abs(number("Total") - pick["hours"] * pick["dollars_per_hour"]) < 0.01
    words = all(len(plan.get(name, "").replace("_", "").strip()) >= 5 for name in ("Why this one", "Save a checkpoint every", "Turn it off"))
    return [
        (saved and "carrying on from step 60" in done.stdout, f"I cut the power at step 70. The next run should carry on from step 60.{why(done) or why(cut)}"),
        (seen["same"] and seen["score"] >= 0.9, "The resumed run should end the same as a run that never stopped. "
         f"What did the checkpoint leave out?{why(done)}"),
        (planned and words, "Pick the cheapest machine that has enough memory and meets the deadline. Total is hours times price. Fill in every line."),
    ]


LESSONS = {
    "1.1": ("Learning From Examples", "train a small model that beats a baseline", ["train_pets.py"], check_train),
    "1.2": ("Memorizing vs. Learning", "catch a model that memorizes, and fix it", ["fix_overfit.py"], check_gap),
    "2.1": ("A Small Neural Network", "train and save a tiny neural network", ["tiny_net.py"], check_net),
    "2.2": ("Why AI Needs GPUs", "work out if a model fits on a GPU", ["gpu_fit.py"], check_fit),
    "3.1": ("Save, Resume, and Choose the Machine", "resume training, and plan the machine", ["resume_train.py", "machine_plan.md"], check_resume),
}
