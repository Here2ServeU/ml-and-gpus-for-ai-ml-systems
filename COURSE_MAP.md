# Course map

**Course 8 of 12** · 120 minutes · 3 stages, 5 lessons, in sections of 3 to 5 minutes, plus a lab

## The one picture

A CPU is one expert chef. A GPU is a thousand helpers who each chop one carrot.

## Stage 1: How Machines Learn (45 min)

**Goal:** Train a small model and learn when not to trust it.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[1.1 Learning From Examples](stage-1/lesson-1-1/README.md)** | Rules vs. Examples | 4 min | Why nobody can write every rule by hand. |
|  | Features and Labels | 4 min | Turn a pet card into numbers. |
|  | Guess, Measure, Adjust | 5 min | Watch the loss go down, step by step. |
|  | Lab and checkpoint | 12 min | Train a small model on pet data and predict one new pet. |
| **[1.2 Memorizing vs. Learning](stage-1/lesson-1-2/README.md)** | The Perfect Score That Failed | 4 min | 100% in training, poor on new data. |
|  | Read the Gap | 4 min | Plot training and validation scores. |
|  | Data Leaks | 3 min | A column that gives the answer away. |
|  | Lab and checkpoint | 9 min | Make a model overfit on purpose, then fix it. |

## Stage 2: Deep Learning and the Chip (50 min)

**Goal:** See what a neural network does, and why it loves GPUs.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[2.1 A Small Neural Network](stage-2/lesson-2-1/README.md)** | What a Layer Does | 5 min | Multiply, add, and pass it on. |
|  | Forward and Back | 5 min | One guess and one correction, drawn on paper first. |
|  | Train It | 4 min | A tiny network on small pictures, on your laptop. |
|  | Lab and checkpoint | 11 min | Train a tiny network and save it. |
| **[2.2 Why AI Needs GPUs](stage-2/lesson-2-2/README.md)** | CPU vs. GPU | 4 min | A few big jobs, or many small ones. |
|  | Will It Fit? | 5 min | 7 billion numbers × 2 bytes is about 14 GB. At 4 bits, about 3.5 GB. Then add working space. |
|  | Read the Meter | 4 min | Memory, use, and heat in a saved nvidia-smi report. |
|  | Lab and checkpoint | 12 min | Work out which of five models fit on three GPU sizes. No GPU needed. |

## Stage 3: Train Smart and Hand Off (25 min)

**Goal:** Keep GPU time short, save your work, and pass the gate.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[3.1 Save, Resume, and Choose the Machine](stage-3/lesson-3-1/README.md)** | Save and Resume | 4 min | Stop a run halfway and carry on. |
|  | Train, Fine-Tune, or Just Use? | 4 min | Most teams should start with a model that exists. |
|  | Pick the Machine | 4 min | Laptop, CPU server, or GPU. Cost × hours. |
|  | Lab and checkpoint | 13 min | Train, stop, resume, and write a one-page machine plan with its cost. |

## The promise, and what proves it

> By the end, you train a small model, spot when it is only memorizing, work out if a model fits on a GPU, and choose the right machine for the job.

`make ready` runs one check for each lesson.

| Lesson | You can | What proves it |
|:-:|---|---|
| 1.1 | Train a small model that beats a baseline | The model beats a simple "always guess the same" baseline, and make check passes. |
| 1.2 | Catch a model that memorizes, and fix it | The gap gets smaller, and make my-check passes. |
| 2.1 | Train and save a tiny neural network | It reaches the target score on the validation set, and make check passes. |
| 2.2 | Work out if a model fits on a GPU | Your answers match the checker, and make my-check passes. |
| 3.1 | Resume training, and plan the machine | The resumed run reaches the target, and make ready is green. |

In this repo, `make my-check` scores your own work, and `make check` tests the course itself.

## Where it leads

Zero to AI Ch 02–04, 13
