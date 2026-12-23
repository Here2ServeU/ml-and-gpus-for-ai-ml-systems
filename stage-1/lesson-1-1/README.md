# Lesson 1.1: Learning From Examples

**Stage 1: How Machines Learn** · 25 minutes · free, on a normal laptop. No GPU needed

> **Core idea:** Show it examples. It finds the pattern.

**Remember this?** What does F1 tell you that accuracy hides? *(Whether the model finds the rare yeses.)*

## The story

Nobody gives a child a rule book for "dog." You point at dogs. After enough of them, the child points at a new
one and says "dog."

## The three steps

| Step | What you do |
|---|---|
| **1. Show it** | Examples with answers |
| **2.** | Let it guess, and measure how wrong it is |
| **3.** | Adjust and repeat |

## New words

| Word | Plain words |
|---|---|
| **Feature** | A fact the model looks at |
| **Label** | The right answer |
| **Training** | Learning from examples |
| **Loss** | How wrong the guess is |

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Rules vs. Examples | 4 min |
| 2. Features and Labels | 4 min |
| 3. Guess, Measure, Adjust | 5 min |
| 4. Lab and checkpoint | 12 min |

---

## 1. Rules vs. Examples (4 min)

Try to write rules for "dog". Four legs? So does a table. Barks? Not all day. Fur? So does a cat.

Every rule has an exception, and you'd never finish. So we turn it around:

| The old way | The new way |
|---|---|
| A person writes the rules | A person collects examples |
| The computer follows them | The computer finds the pattern |

Use rules when the rules are short and clear, like adding tax. Use examples when nobody can write the rules down.

## 2. Features and Labels (4 min)

A model only reads numbers. So we turn each pet card into numbers first.

<!-- run -->
```bash
python stage-1/lesson-1-1/demo/one_card.py
```

**You should see:**

```text
age            0.1
is a dog       1.0
is a cat       0.0
is small       1.0
is large       0.0
house-trained  1.0
always 1       1.0
```

- Each number is a **feature**: a fact the model looks at. Yes is 1 and no is 0.
- The **label** is the right answer: was this pet adopted soon?

The age is divided by 20, so every number is about the same size. That helps the model learn. The last one is always 1. It gives
the model a starting point.

## 3. Guess, Measure, Adjust (5 min)

Here's the smallest model there is. It has **one dial**. The hidden pattern is "times 3", and nobody tells it.

**Guess first:** will the loss go up or down?

<!-- run -->
```bash
python stage-1/lesson-1-1/demo/one_dial.py
```

**You should see:**

```text
step 1: dial 0.00  loss 67.50
step 2: dial 0.90  loss 33.08
step 3: dial 1.53  loss 16.21
step 4: dial 1.97  loss 7.94
step 5: dial 2.28  loss 3.89
step 6: dial 2.50  loss 1.91
```

Read it like this, one line at a time:

1. **Guess** with the dial where it is.
2. **Measure** how wrong the guesses are. That's the **loss**.
3. **Adjust** the dial a little, in the direction that makes the loss smaller.

After six steps the dial is at 2.50. It keeps creeping toward 3. That's all **training** is. A big AI model does the same thing,
with billions of dials.

---

## Break it, then fix it

This little model sorts fruit by weight. It gets all six tests right:

<!-- run -->
```bash
python stage-1/lesson-1-1/demo/mixed_labels.py
```

**You should see:**

```text
right: 6 of 6
```

1. Open `stage-1/lesson-1-1/demo/mixed_labels.py`. Change `MIX = False` to `MIX = True`. Save, and run it.

**You should see:**

```text
right: 0 of 6
```

The code didn't change, and the fruit didn't change. The **labels** were in the wrong order, so it learned the wrong thing very
well. When a score collapses, look at your labels before you blame the model.

2. Put `False` back.

## Lab (12 min)

**Your job:** Train a small model on pet data and predict one new pet.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-1/lesson-1-1/practice/train_pets.py my-work/` | `Copy-Item stage-1/lesson-1-1/practice/train_pets.py my-work/` |

Open `my-work/train_pets.py`, and fill the three gaps:

- [ ] **Gap 1:** how wrong is each guess?
- [ ] **Gap 2:** move the weights. It's the same idea as `dial -= step_size * push`.
- [ ] **Gap 3:** score a baseline that says yes to every pet. `np.ones(len(y_check))` is a list of all yeses.

```bash
python my-work/train_pets.py
```

**You should see:** the loss goes down, your F1 beats the baseline, and the new kitten gets a chance above 50%.

## Checkpoint

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=1.1` | `python course.py my-check 1.1` |

**You should see:**

```text
Lesson 1.1 - Learning From Examples
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | Do this |
|---|---|
| `NameError: name '____' is not defined` | A gap is still there. Search the file for `____` |
| The loss goes **up** | The weights move the wrong way. Wrong is the guess minus the truth |
| `f1( ) missing 1 required argument` | It needs the truth first, then the guesses |
| `No module named 'numpy'` | You're outside the box. Turn on `.venv` |

## Self-check

1. What is a baseline for?
2. What does a falling loss mean?

<details><summary>Answers</summary>

1. It shows whether the model learned anything useful.
2. The guesses are getting closer to the answers.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Play the dial game. Think of a number, and only answer "too high" or "too low". They're training.

## Your win

**You trained a model.** Next: catch one that cheats.

Go to **[Lesson 1.2: Memorizing vs. Learning](../../stage-1/lesson-1-2/README.md)**.

---

📚 Part of **ML and GPUs for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
