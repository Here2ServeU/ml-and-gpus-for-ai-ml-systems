# ML and GPUs for AI/ML Systems

**By the end, you train a small model, spot when it is only memorizing, work out if a model fits on a GPU, and choose the right machine for the job.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free, on a normal laptop. No GPU needed.

## Start here

You need no IT experience. Never opened a terminal? START-HERE shows you how.

1. **Watch the setup video for your computer.** Only that one. Pause when you need to, and type along.
   - Mac: [Install Git, Python and VS Code on a Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) <!-- TODO: swap in Emmanuel's own T2S Mac video -->
   - Windows: [Install Git, Python and VS Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) <!-- TODO: swap in Emmanuel's own T2S Windows video -->
2. Follow **[START-HERE.md](START-HERE.md)**. You'll meet the terminal, and download the course.
3. Open **[Lesson 1](lesson-01-learning-from-examples/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The promise

> By the end, you train a small model, spot when it is only memorizing, work out if a model fits on a GPU, and choose the right machine for the job.

## The one picture

**A CPU is one expert chef. A GPU is a thousand helpers who each chop one carrot.**

| In the kitchen | In AI | Lesson |
|---|---|:-:|
| Tasting and fixing the soup | Training: guess, measure, adjust | 1 |
| A cook who only knows one recipe | A model that memorizes | 2 |
| Three cooks and a head chef | Layers in a neural network | 3 |
| One expert chef, or a thousand helpers | A CPU, or a GPU | 4 |
| Renting the kitchen by the hour | Checkpoints, and picking the machine | 5 |

## The journey: 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| 1 | [Learning From Examples](lesson-01-learning-from-examples/README.md) | *Show it examples. It finds the pattern.* | `train_pets.py` | 25 min |
| 2 | [Memorizing vs. Learning](lesson-02-memorizing-vs-learning/README.md) | *Good on homework, bad on the test.* | `fix_overfit.py` | 20 min |
| 3 | [A Small Neural Network](lesson-03-a-small-neural-network/README.md) | *Small steps, stacked in layers.* | `tiny_net.py` | 25 min |
| 4 | [Why AI Needs GPUs](lesson-04-why-ai-needs-gpus/README.md) | *One expert chef, or a thousand helpers?* | `gpu_fit.py` | 25 min |
| 5 | [Save, Resume, and Choose the Machine](lesson-05-save-resume-choose-the-machine/README.md) | *Pay for work, not for waiting.* | `resume_train.py`, `machine_plan.md` | 25 min |

**25 + 20 + 25 + 25 + 25 = 120 minutes.** Setup and the Terminal Bridge are outside the clock.
Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## What this course is, and isn't

This course teaches how a model learns, and how to match it to a machine.

**Not yet:** deep PyTorch, the full math behind training, writing GPU code and training on many machines at once.

## What you'll be able to do

- Train a small model that beats a baseline
- Catch a model that memorizes, and fix it
- Train and save a tiny neural network
- Work out if a model fits on a GPU
- Resume training, and plan the machine

## Check your work

| Command | Shortcut, if you have `make` | What it tells you |
|---|---|---|
| `python course.py check` | `make check` | Does the course work on this computer? |
| `python course.py my-check` | `make my-check` | A score for your own work, with hints |
| `python course.py ready` | `make ready` | Have you finished every lab? |

You save your files in [my-work/](my-work/README.md). Try each lab before you open [solutions/](solutions/README.md).

**No GPU needed.** You train real models here, with plain numpy. They're tiny, so your laptop finishes in seconds. For the GPU
lessons, you do the memory math and read a saved report. The prices are practice prices.

## Learn together

It's more fun with someone beside you. See [LEARN-TOGETHER.md](LEARN-TOGETHER.md).

## Where this course fits

This is **course 8 of 12**. It's the fourth specialty. Take Python for AI/ML Systems first, because you'll read and finish short scripts.

| # | Course | |
|:-:|---|---|
| 1 | [Linux for AI/ML Systems](https://github.com/Here2ServeU/linux-for-ai-ml-systems) | Foundation |
| 2 | [Python for AI/ML Systems](https://github.com/Here2ServeU/python-for-ai-ml-systems) | Foundation |
| 3 | [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems) | Foundation |
| 4 | [Cloud for AI/ML Systems](https://github.com/Here2ServeU/cloud-for-ai-ml-systems) | Foundation |
| 5 | [Kubernetes for AI/ML Systems](https://github.com/Here2ServeU/kubernetes-for-ai-ml-systems) | Specialty |
| 6 | [LLMs for AI/ML Systems](https://github.com/Here2ServeU/llms-for-ai-ml-systems) | Specialty |
| 7 | [RAG for AI/ML Systems](https://github.com/Here2ServeU/rag-for-ai-ml-systems) | Specialty |
| **8** | **ML and GPUs for AI/ML Systems** | **You are here** |
| 9 | [MLOps for AI/ML Systems](https://github.com/Here2ServeU/mlops-for-ai-ml-systems) | Specialty |
| 10 | [AI Agents for AI/ML Systems](https://github.com/Here2ServeU/ai-agents-for-ai-ml-systems) | Specialty |

It leads to **Zero to AI Ch 02–04, 13**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
