# ML and GPUs for AI/ML Systems

**By the end, you train a small model, spot when it is only memorizing, work out if a model fits on a GPU, and choose the right machine for the job.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free, on a normal laptop. No GPU needed.

## Start here

1. **Watch one setup video.** It installs Git, Python and VS Code: **[Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0)** · **[Windows](https://www.youtube.com/watch?v=f091sbQSv7I)**
2. Follow **[START-HERE.md](START-HERE.md)** to download the course and build your box.
3. Open **[Lesson 1.1](stage-1/lesson-1-1/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The one picture

**A CPU is one expert chef. A GPU is a thousand helpers who each chop one carrot.**

| In the kitchen | In AI | Lesson |
|---|---|:-:|
| Tasting and fixing the soup | Training: guess, measure, adjust | 1.1 |
| A cook who only knows one recipe | A model that memorizes | 1.2 |
| Three cooks and a head chef | Layers in a neural network | 2.1 |
| One expert chef, or a thousand helpers | A CPU, or a GPU | 2.2 |
| Renting the kitchen by the hour | Checkpoints, and picking the machine | 3.1 |

## The journey: 3 stages, 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| | **Stage 1: How Machines Learn** | | | **45 min** |
| 1.1 | [Learning From Examples](stage-1/lesson-1-1/README.md) | *Show it examples. It finds the pattern.* | `train_pets.py` | 25 min |
| 1.2 | [Memorizing vs. Learning](stage-1/lesson-1-2/README.md) | *Good on homework, bad on the test.* | `fix_overfit.py` | 20 min |
| | **Stage 2: Deep Learning and the Chip** | | | **50 min** |
| 2.1 | [A Small Neural Network](stage-2/lesson-2-1/README.md) | *Small steps, stacked in layers.* | `tiny_net.py` | 25 min |
| 2.2 | [Why AI Needs GPUs](stage-2/lesson-2-2/README.md) | *One expert chef, or a thousand helpers?* | `gpu_fit.py` | 25 min |
| | **Stage 3: Train Smart and Hand Off** | | | **25 min** |
| 3.1 | [Save, Resume, and Choose the Machine](stage-3/lesson-3-1/README.md) | *Pay for work, not for waiting.* | `resume_train.py`, `machine_plan.md` | 25 min |

Setup time is separate. Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## Check your work

| Command | Windows, or no `make` | What it tells you |
|---|---|---|
| `make check` | `python course.py check` | Does the course work on this computer? |
| `make my-check` | `python course.py my-check` | A score for your own work, with hints |
| `make ready` | `python course.py ready` | Have you finished every lab? |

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
| 4 | Cloud for AI/ML Systems | Foundation |
| 5 | Kubernetes for AI/ML Systems | Specialty |
| 6 | LLMs for AI/ML Systems | Specialty |
| 7 | RAG for AI/ML Systems | Specialty |
| **8** | **ML and GPUs for AI/ML Systems** | **You are here** |
| 9 | MLOps for AI/ML Systems | Specialty |
| 10 | AI Agents for AI/ML Systems | Specialty |

It leads to **Zero to AI Ch 02–04, 13**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
