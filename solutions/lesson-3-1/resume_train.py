"""Train, stop, and carry on from the last checkpoint.

  python my-work/resume_train.py --stop-at 60    pretend the power goes out at step 60
  python my-work/resume_train.py                 carry on to the end
"""
import os
import sys; sys.path.insert(0, ".")  # find the lab folder

import numpy as np

from lab.pictures import make
from lab.tiny import score, start, train_step

CHECKPOINT, STEPS, SAVE_EVERY = "my-work/checkpoint.npz", 120, 20

stop_at = int(sys.argv[sys.argv.index("--stop-at") + 1]) if "--stop-at" in sys.argv else None
X, y = make(300, seed=1)
X_check, y_check = make(100, seed=2)


def save(state):
    # Gap 1: a checkpoint needs three things to carry on. You have the weights. What are the other two?
    np.savez(CHECKPOINT, weights=state["weights"], speed=state["speed"], step=state["step"])


if os.path.exists(CHECKPOINT):
    # Gap 2: load the checkpoint. np.load opens the file, and dict( ) turns it into a state.
    state = dict(np.load(CHECKPOINT))
    print(f"carrying on from step {int(state['step'])}")
else:
    state = start()
    print("starting from step 0")

while state["step"] < STEPS:
    state = train_step(state, X, y)
    # Gap 3: save when the step number divides evenly by SAVE_EVERY.
    if state["step"] % SAVE_EVERY == 0:
        save(state)
    if state["step"] == stop_at:
        sys.exit(f"power cut at step {stop_at}")

np.savez("my-work/final.npz", weights=state["weights"])
print(f"done at step {int(state['step'])}. Right on new pictures: {score(state, X_check, y_check):.0%}")
