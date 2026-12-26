# Lesson 5: Save, Resume, and Choose the Machine

25 minutes · free, on a normal laptop. No GPU needed

> **Core idea:** Pay for work, not for waiting.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** The model file fits exactly. Is that enough? *(No. Running it needs extra memory.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You type a long paper and never press save. The power goes out at the last page. Now imagine you were paying
by the hour.

**Your station:** the fifth one. You **rent the kitchen**, and save your work.

```text
taste and fix -> catch the memorizer -> stack the cooks -> bring in the helpers -> [RENT THE KITCHEN]
```

**Three steps today:**

1. Save checkpoints often
2. Resume from the last one
3. Pick the smallest machine that does the job

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Save and Resume | 4 min |
| 2. Train, Fine-Tune, or Just Use? | 4 min |
| 3. Pick the Machine | 4 min |
| 4. Lab and checkpoint | 13 min |

---

## 1. Save and Resume (4 min)

A long training run can take hours or days. Computers restart. Cheap rented machines can be taken back. So you press save.

**Guess first:** the power goes out at step 70. Where do you start again?

<!-- run -->
```bash
python lesson-05-save-resume-choose-the-machine/demo/lost_work.py
```

**You should see:**

```text
power cut at step 70
you start again from step 0, so you lost 70 steps
```

A **checkpoint** holds everything you need to carry on:

| Save this | Why |
|---|---|
| **The weights** | What the model has learned |
| **The optimizer state** | How fast each weight was moving, and which way |
| **The step number** | Where you were |

Leave out the middle one, and the run starts again from a standstill. It still works, but it isn't the same run.

## New words

| Word | Plain words |
|---|---|
| **Checkpoint** | Saved training progress |
| **Resume** | Carry on from a checkpoint |
| **Fine-tuning** | More training for a model that already exists |

One more, for later in this lesson: **Inference**: using a trained model.

## 2. Train, Fine-Tune, or Just Use? (4 min)

Training from zero is the most expensive choice. Most teams never need it. Ask these four questions, in order:

**Guess first:** do most teams need to train from zero?

<!-- run -->
```bash
python lesson-05-save-resume-choose-the-machine/demo/just_use.py
```

**You should see:**

```text
1. Does an existing model already do it well?
   yes -> just use it
2. Does it do it well once you give it examples or pages?
   yes -> use it with a better prompt, or RAG
3. Do you need its style or format to change?
   yes -> fine-tune it
4. Is there truly nothing like it?
   yes -> train your own
```

| Word | Plain words | Cost |
|---|---|---|
| **Inference** | Using a trained model | Lowest |
| **Fine-tuning** | More training for a model that already exists | Medium |
| **Training from zero** | Teaching a new model everything | Highest |

## 3. Pick the Machine (4 min)

You pay by the hour, busy or not. So the real price is **cost x hours**, not the price tag.

**Guess first:** which job costs less, the slow GPU or the fast one?

<!-- run -->
```bash
python lesson-05-save-resume-choose-the-machine/demo/cost_hours.py
```

**You should see:**

```text
slow GPU: 30 hours x $1.00 = $30.00
fast GPU: 6 hours x $4.00 = $24.00
```

The fast one costs four times more for each hour, and it's still cheaper in the end. Check three things, in this order:

1. **Does it fit?** Enough memory, with working space.
2. **Is it done in time?**
3. **What's the total?** Take the cheapest one that passed 1 and 2.

Then plan the end: **when do you turn it off?** An idle GPU costs as much as a busy one.

---

## Break it, then fix it

You saw it above: the power goes out at step 70, and all 70 steps are gone. Lose it once here, where it's safe.

1. Open `lesson-05-save-resume-choose-the-machine/demo/lost_work.py`. Change `SAVE_EVERY = None` to `SAVE_EVERY = 20`. Save, and run it.

**You should see:**

```text
power cut at step 70
you start again from step 60, so you lost 10 steps
```

2. What if you saved after every step? You'd lose nothing, and you'd spend a lot of time saving. Pick a number in between.

## Lab (13 min)

**Your job:** Train, stop, resume, and write a one-page machine plan with its cost.

Copy the two half-done files:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-05-save-resume-choose-the-machine/practice/machine_plan.md lesson-05-save-resume-choose-the-machine/practice/resume_train.py my-work/` | `Copy-Item lesson-05-save-resume-choose-the-machine/practice/machine_plan.md,lesson-05-save-resume-choose-the-machine/practice/resume_train.py my-work/` |

**First, save and resume.** Open `my-work/resume_train.py`, and fill the three gaps:

- [ ] **Gap 1:** the other two things a checkpoint needs. Look at `start` in `lab/tiny.py` for their names.
- [ ] **Gap 2:** load the checkpoint.
- [ ] **Gap 3:** when to save.

Then cut the power on purpose, and carry on:

```bash
python my-work/resume_train.py --stop-at 70
python my-work/resume_train.py
```

**You should see:** `power cut at step 70`, then `carrying on from step 60`, then a score above 90%.

To start over, delete `my-work/checkpoint.npz`.

**Then, plan the machine.** Open `data/machines.json`. It has one job and four machines. Fill in `my-work/machine_plan.md`:

- [ ] The machine that fits, is done in time and costs the least.
- [ ] The total, and why you picked it.
- [ ] How often you save, and when you turn it off.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 5` | `make my-check LESSON=5` |

**You should see:**

```text
Lesson 5 - Save, Resume, and Choose the Machine
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker cuts the power itself, resumes your run, and compares it with a run that never stopped.

Then run the finish line for the whole course:

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make ready` | `python course.py ready` |

Every line should say `[OK]`.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `SyntaxError` on the `np.savez` line | The save line isn't written the way Python wants | It takes names and values, like `weights=state["weights"]`, with commas between |
| `KeyError: 'speed is not a file in the archive'` | The save file doesn't match the code | The old checkpoint is missing something. Delete it, and train again |
| It says `starting from step 0` the second time | There's nothing to resume from | No checkpoint was saved. Look at gap 3 |
| "Pick the cheapest machine" | Another machine does the job for less | Cross out the ones that don't fit, then the ones that are too slow. Then compare totals |

## Self-check

1. When is a GPU a waste?
2. What must a checkpoint hold to resume training?

<details><summary>Answers</summary>

1. When the job is small, or the GPU sits idle.
2. The weights, the optimizer state, and the step number.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Tell them about the long paper with no save. Then ask: "What if you paid by the hour while you typed?"

## Your win

**You can train and plan.** Next: MLOps, to keep models healthy.

Bring your own project to the **[capstone](../docs/CAPSTONE.md)**.

---

📚 Part of **ML and GPUs for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
