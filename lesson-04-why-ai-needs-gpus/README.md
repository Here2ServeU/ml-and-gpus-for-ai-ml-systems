# Lesson 4: Why AI Needs GPUs

25 minutes · free, on a normal laptop. No GPU needed

> **Core idea:** One expert chef, or a thousand helpers?

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What changes during training? *(The weights.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You need 10,000 carrots chopped. One master chef is fast, but works on a few at a time. A thousand helpers
finish first.

**Your station:** the fourth one. You **bring in the helpers**.

```text
taste and fix -> catch the memorizer -> stack the cooks -> [BRING IN THE HELPERS] -> rent the kitchen
```

**Three steps today:**

1. **Know the job:** many small sums at once
2. Do the memory math
3. **Read the meter:** `nvidia-smi`

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. CPU vs. GPU | 4 min |
| 2. Will It Fit? | 5 min |
| 3. Read the Meter | 4 min |
| 4. Lab and checkpoint | 12 min |

---

## 1. CPU vs. GPU (4 min)

Your network did thousands of small sums, and most of them didn't need to wait for each other.

| | CPU | GPU |
|---|---|---|
| **Like** | One expert chef | A thousand helpers |
| **Good at** | A few hard jobs, one after another | The same small job, many times at once |
| **In AI** | Loading files, running your app | Training, and running big models |

Even without a GPU, you can feel the idea. Here are 200,000 small sums, one at a time and then all together:

**Guess first:** will both ways give the same answer?

<!-- run -->
```bash
python lesson-04-why-ai-needs-gpus/demo/chef_or_helpers.py
```

**You should see:**

```text
same answer: True
faster together: True
```

Same answer, less waiting. numpy hands the whole pile over at once. A GPU takes that idea much further.

## New words

| Word | Plain words |
|---|---|
| **GPU** | A chip that does many small sums at once |
| **VRAM** | The GPU's own memory |
| **Batch** | Examples handled together |

Two more, for later in this lesson: **Precision**: how many bytes each number uses. **Quantization**: storing numbers in fewer bits.

## 2. Will It Fit? (5 min)

A GPU has its own memory, called **VRAM**. If the model doesn't fit, it won't run. So do this math first:

```text
memory = how many numbers x bytes for each number, plus working space
```

**Guess first:** will a model with 7 billion numbers fit in 16 GB?

<!-- run -->
```bash
python lesson-04-why-ai-needs-gpus/demo/memory_math.py
```

**You should see:**

```text
7 billion, 2 bytes each: 7 x 2 = 14 GB, plus about 20% working space = 16.8 GB
7 billion, 4 bits each: 7 x 0.5 = 3.5 GB, plus about 20% working space = 4.2 GB
```

**Precision** is how many bytes each number uses. **Quantization** stores numbers in fewer bits. It's like saving a photo at lower
quality: the file is much smaller, and often you can't tell. Sometimes you can, so test it.

The 20% is a rule of thumb for **running** a model. A long chat or a big batch needs more. **Training** needs a lot more, because
it also keeps the corrections.

## 3. Read the Meter (4 min)

`nvidia-smi` is the dashboard of a GPU. You type it on the computer that has the GPU. Here's a saved report, so you can practice:

**Guess first:** which number tells you if the GPU is busy?

<!-- run -->
```bash
python lesson-04-why-ai-needs-gpus/demo/read_meter.py
```

**You should see:**

```text
+-----------------------------------------------------------------------------------------+
| GPU  Name                     | Temp   Power        | Memory-Usage          | GPU-Util  |
|===============================+=====================+=======================+===========|
|   0  Practice GPU 24GB        | 41C    62W / 300W   | 22118MiB / 24576MiB   |      6%   |
|   1  Practice GPU 24GB        | 74C   281W / 300W   | 19870MiB / 24576MiB   |     97%   |
|   2  Practice GPU 24GB        | 33C    18W / 300W   |     4MiB / 24576MiB   |      0%   |
+-----------------------------------------------------------------------------------------+

GPU 0: 90% full, 6% busy -> full but idle. Is it waiting for data?
GPU 1: 81% full, 97% busy -> working hard
GPU 2: 0% full, 0% busy -> empty. You may be paying for nothing
```

Two numbers matter most:

- **Memory-Usage:** how full it is.
- **GPU-Util:** how busy it is.

GPU 0 is the interesting one. It's full, and it's bored. Often that means the helpers are waiting for carrots, because the data
arrives too slowly.

---

## Break it, then fix it

A **batch** is how many examples you handle together. Bigger batches keep the helpers busy, and need more memory.

<!-- run -->
```bash
python lesson-04-why-ai-needs-gpus/demo/batch_plan.py
```

**You should see:**

```text
batch 8: needs 18.0 of 24 GB
fits
```

1. Open `lesson-04-why-ai-needs-gpus/demo/batch_plan.py`. Change `BATCH = 8` to `16`. Save, and run it. It still fits.
2. Try `32`.

**You should see:**

```text
batch 32: needs 30.0 of 24 GB
FAILS: out of memory
```

3. Bring it back down. What's the biggest batch that fits? *(20)*

"Out of memory" is the most common GPU error there is. Now you know the first fix.

## Lab (12 min)

**Your job:** Work out which of five models fit on three GPU sizes. No GPU needed.

Five models, three GPUs. Which ones fit? Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-04-why-ai-needs-gpus/practice/gpu_fit.py my-work/` | `Copy-Item lesson-04-why-ai-needs-gpus/practice/gpu_fit.py my-work/` |

Open `my-work/gpu_fit.py`, and fill the two gaps:

- [ ] **Gap 1:** the memory each model needs, with working space.
- [ ] **Gap 2:** does this GPU have enough?

Before you run it, guess on paper: which model fits on none of them?

```bash
python my-work/gpu_fit.py
```

**You should see:** one line for each model, with its memory and the GPUs it fits on.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 4` | `make my-check LESSON=4` |

**You should see:**

```text
Lesson 4 - Why AI Needs GPUs
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker also tries models and GPUs you haven't seen, so let the code do the math.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| "Did you add the working space?" | A model needs room to work, not only to sit | Multiply by `WORKING_SPACE`, not only by the bytes |
| `TypeError: string indices` | You're using the whole model as if it were a list | `model` is a dictionary. Ask for `model["billions"]` |

## Self-check

1. The model file fits exactly. Is that enough?
2. Memory is full but use is low. What might that mean?

<details><summary>Answers</summary>

1. No. Running it needs extra memory.
2. The GPU is waiting, often for data.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Use the carrots. Then do the 7 billion math out loud, with no computer.

## Your win

**You can do the memory math.** Next: spend money wisely.

Go to **[Lesson 5: Save, Resume, and Choose the Machine](../lesson-05-save-resume-choose-the-machine/README.md)**.

---

📚 Part of **ML and GPUs for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
