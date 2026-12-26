# Lesson 2: Memorizing vs. Learning

20 minutes · free, on a normal laptop. No GPU needed

> **Core idea:** Good on homework, bad on the test.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What is a baseline for? *(It shows whether the model learned anything useful.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

A student memorizes last year's answers. The practice test is perfect. The real test has new questions, and he
fails.

**Your station:** the second one. You **catch the memorizer**.

```text
taste and fix -> [CATCH THE MEMORIZER] -> stack the cooks -> bring in the helpers -> rent the kitchen
```

**Three steps today:**

1. Hide some data
2. Compare the two scores
3. **Fix the gap:** simpler model or more data

## Your 20 minutes

| Section | Time |
|---|:-:|
| 1. The Perfect Score That Failed | 4 min |
| 2. Read the Gap | 4 min |
| 3. Data Leaks | 3 min |
| 4. Lab and checkpoint | 9 min |

---

## 1. The Perfect Score That Failed (4 min)

This model has a simple trick. It looks for the closest pet it has seen before, and copies the answer.

**Guess first:** it copies the closest pet it has seen. What will it score on pets it already studied?

<!-- run -->
```bash
python lesson-02-memorizing-vs-learning/demo/perfect_score.py
```

**You should see:**

```text
on examples it studied: 100%
on new examples:        66%
```

100% on the pets it studied. Of course. Each pet's closest match is itself. On new pets, it falls apart.

That's **overfitting**: memorizing instead of learning. If you only looked at the first number, you'd ship it.

## New words

| Word | Plain words |
|---|---|
| **Overfitting** | Memorizing instead of learning |
| **Validation set** | Data used to choose between models |
| **Test set** | Data used once at the end |

One more, for later in this lesson: **Data leak**: the answer sneaks into the question.

## 2. Read the Gap (4 min)

Let the model ask more neighbors before it answers. It asks **k** of them, and takes a vote. A bigger k is a simpler, calmer model.

**Guess first:** which k has the smallest gap that still does well?

<!-- run -->
```bash
python lesson-02-memorizing-vs-learning/demo/read_the_gap.py
```

**You should see:**

```text
 k  studied  new   gap
 1   100%    66%   34 points
 3    90%    79%   11 points
 9    86%    82%    4 points
15    85%    84%    1 points
79    54%    49%    5 points
```

Read the **gap** between the two scores:

| What you see | What it means |
|---|---|
| Studied high, new low | **Overfitting.** Try a simpler model, or more data |
| Both about the same, and good | It learned the pattern |
| Both low | **Too simple.** It misses the pattern |

Look at the bottom row. With 79 neighbors out of 80, it asks nearly everyone, every time. It stopped looking at the pet.

**Three piles, three jobs:** study with the training set. Choose with the **validation set**. Open the **test set** once, at the
very end.

## 3. Data Leaks (3 min)

A **data leak** is when the answer sneaks into the question. Say your table has a column called "goodbye party booked". It's only
filled in **after** a pet is picked. The model will love that column.

Ask this about every column: **"Would I really know this before I need the answer?"** If not, take it out.

A score that looks too good to be true usually is.

---

## Break it, then fix it

This demo has the leaky column in it:

<!-- run -->
```bash
python lesson-02-memorizing-vs-learning/demo/leak.py
```

**You should see:**

```text
on new examples: 100%
```

100% on new pets! Don't celebrate.

1. Open `lesson-02-memorizing-vs-learning/demo/leak.py`. Find the leaky column in the comment.
2. Change `USE_LEAK = True` to `USE_LEAK = False`. Save, and run it.

**You should see:**

```text
on new examples: 82%
```

That's the honest score. In real life, nobody has booked the party yet. Put `True` back when you're done.

## Lab (9 min)

**Your job:** Make a model overfit on purpose, then fix it.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-02-memorizing-vs-learning/practice/fix_overfit.py my-work/` | `Copy-Item lesson-02-memorizing-vs-learning/practice/fix_overfit.py my-work/` |

Open `my-work/fix_overfit.py`, and fill the three gaps:

- [ ] **Gap 1:** the pets it has not studied, features and answers.
- [ ] **Gap 2:** the gap between the two scores.
- [ ] **Gap 3:** which score is fair to choose by? The options are `studied`, `new` and `gap`.

```bash
python my-work/fix_overfit.py
```

**You should see:** seven rows. The gap starts at 34 points and shrinks. The last line names the best k.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 2` | `make my-check LESSON=2` |

**You should see:**

```text
Lesson 2 - Memorizing vs. Learning
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| `KeyError: '____'` | The score's name is still a gap | Gap 3 sits inside quotes. Type the name of a score there |
| Every gap is 0 | You compared one score with itself | You scored the studied pets twice. Look at gap 1 |
| The best is k=1 | You picked the model that memorizes best | You chose by the studied score. That rewards memorizing |

## Self-check

1. Training is great and validation is poor. What is it?
2. Which set picks the best model?

<details><summary>Answers</summary>

1. Overfitting.
2. The validation set, not the test set.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Ask them to memorize three phone numbers, then ask for a fourth. What did they learn?

## Your win

**You can spot a cheater.** Next: build a tiny brain.

Go to **[Lesson 3: A Small Neural Network](../lesson-03-a-small-neural-network/README.md)**.

---

📚 Part of **ML and GPUs for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
