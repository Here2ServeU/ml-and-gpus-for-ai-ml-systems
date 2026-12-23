"""Common mistakes, and the score each one should get: (lesson, file, old text, new text, points)."""
WRONG = [
    ("1.1", "train_pets.py", "wrong = guesses - y", "wrong = y - guesses", [False, True, False]),
    ("1.1", "train_pets.py", "np.ones(len(y_check))", "np.zeros(len(y_check))", [True, False, True]),
    ("1.2", "fix_overfit.py", 'row["new"])', 'row["studied"])', [True, False, False]),
    ("1.2", "fix_overfit.py", "X_check, y_check, k)", "X, y, k)", [False, False, False]),
    ("2.1", "tiny_net.py", "RATE, EPOCHS = 0.5, 200", "RATE, EPOCHS = 0.5, 1", [True, False, False]),
    ("2.1", "tiny_net.py", "X @ net[\"w1\"] + net[\"b1\"]", "X @ net[\"w1\"]", [False, True, True]),
    ("2.2", "gpu_fit.py", "WORKING_SPACE = 1.2", "WORKING_SPACE = 1.0", [True, False, False]),
    ("3.1", "resume_train.py", 'speed=state["speed"], step', 'speed=0 * state["speed"], step', [True, False, True]),
    ("3.1", "resume_train.py", "== 0:", "== 1:", [False, True, True]),
    ("3.1", "machine_plan.md", "gpu-24gb", "gpu-80gb", [True, True, False]),
]
