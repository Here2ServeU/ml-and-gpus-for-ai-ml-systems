# Lesson 3: A Small Neural Network

25 minutes · free, on a normal laptop. No GPU needed

> **Core idea:** Small steps, stacked in layers.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Which set picks the best model? *(The validation set, not the test set.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

To tell a cat from a dog, one friend checks the ears, one checks the nose, and one checks the tail. A last
friend listens to all three and decides.

**Your station:** the third one. You **stack the cooks** in layers.

```text
taste and fix -> catch the memorizer -> [STACK THE COOKS] -> bring in the helpers -> rent the kitchen
```

**Three steps today:**

1. Stack the layers
2. Run it forward to get a guess
3. Send the error back and adjust

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. What a Layer Does | 5 min |
| 2. Forward and Back | 5 min |
| 3. Train It | 4 min |
| 4. Lab and checkpoint | 11 min |

---

## 1. What a Layer Does (5 min)

One friend checks the ears. One checks the nose. One checks the tail. A last friend listens to all three.

In a network, each friend is a small sum: **multiply, add, pass it on**. The number you multiply by is a **weight**. It says how
much that clue matters.

**Guess first:** which score will be higher, cat or dog?

<!-- run -->
```bash
python lesson-03-a-small-neural-network/demo/one_layer.py
```

**You should see:**

```text
cat score: 1x2 + 0x-3 + 1x1   = 3.0
dog score: 1x-1 + 0x3 + 1x0.5 = -0.5
passes on: [3. 0.] (anything below zero becomes 0)
```

Pointy ears push toward cat, and a long nose pushes hard toward dog. This animal had no long nose, so cat wins.

One row of these sums is a **layer**. Stack two or more, and you have a **neural network**. The last step, "below zero becomes 0",
matters. Without it, two layers would do no more than one.

## New words

| Word | Plain words |
|---|---|
| **Neural network** | Layers of small math steps |
| **Weight** | A number the model adjusts |
| **Layer** | One row of steps |

One more, for later in this lesson: **Epoch**: one pass through all the data.

## 2. Forward and Back (5 min)

Get a pencil. Here is one guess and one correction, with a single weight:

**Guess first:** the guess is too low. Will the weight go up or down?

<!-- run -->
```bash
python lesson-03-a-small-neural-network/demo/one_correction.py
```

**You should see:**

```text
forward: guess = 3.0 x 2.0 = 6.0
error:   6.0 - 10.0 = -4.0
back:    push = -4.0 x 2.0 = -8.0
adjust:  new weight = 3.8, new guess = 7.6
```

1. **Forward:** run the numbers through, and get a guess.
2. **Error:** the guess was 6, and the truth was 10. Too low by 4.
3. **Back:** send the error back, and ask how much this weight had to do with it.
4. **Adjust:** move the weight a little. The new guess is 7.6. Closer.

A big network does this for every weight at once. Going back through the layers is called **backpropagation**.

## 3. Train It (4 min)

Our network looks at tiny pictures, 5 dots by 5. Some dots are flipped by mistake, like dust on a photo.

**Guess first:** can you still read the letters with dust on them?

<!-- run -->
```bash
python lesson-03-a-small-neural-network/demo/pictures.py
```

**You should see:**

```text
this is L
#....
#....
#....
.....
#####

this is X
#..##
.#.#.
..#..
.#.#.
#....

this is O
..##.
#...#
#...#
#....
.###.
```

You can still read them. Can a network?

- **25 numbers go in**, one for each dot.
- **8 helpers** sit in the middle.
- **3 chances come out**, one for each shape.

It sees all 300 pictures, corrects itself, and goes again. One trip through all the data is an **epoch**. We'll do 200.

---

## Break it, then fix it

The **learning rate** is the size of each step. Picture walking down into a valley, looking for the lowest point:

<!-- run -->
```bash
python lesson-03-a-small-neural-network/demo/too_fast.py
```

**You should see:**

```text
step 1: loss 16.0
step 2: loss 5.8
step 3: loss 2.1
step 4: loss 0.7
step 5: loss 0.3
step 6: loss 0.1
```

1. Open `lesson-03-a-small-neural-network/demo/too_fast.py`. Change `RATE = 0.2` to `RATE = 1.1`. Save, and run it.
2. The loss goes **up**: 16.0, 23.0, 33.2 and on. Each step jumps over the bottom, and lands higher on the other side.
3. Now try `0.01`. It goes down, but so slowly that you'd wait all day.
4. Put `0.2` back.

When the loss jumps around, try a smaller learning rate first.

## Lab (11 min)

**Your job:** Train a tiny network and save it.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-03-a-small-neural-network/practice/tiny_net.py my-work/` | `Copy-Item lesson-03-a-small-neural-network/practice/tiny_net.py my-work/` |

Open `my-work/tiny_net.py`, and fill the three gaps:

- [ ] **Gap 1:** what layer 1 does: multiply, then add.
- [ ] **Gap 2:** the small step for every weight.
- [ ] **Gap 3:** which guesses match the right answers? `argmax(axis=1)` picks the highest chance in each row.

```bash
python my-work/tiny_net.py
```

**You should see:** the loss falls close to 0, and the score on new pictures is above 90%. Your network is saved in
`my-work/net.npz`.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 3` | `make my-check LESSON=3` |

**You should see:**

```text
Lesson 3 - A Small Neural Network
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker loads your saved network and shows it 400 pictures it has never seen.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| `matmul: ... mismatch` | The two tables don't line up | Put `X` first, then `@`, then the weights |
| The loss stays near 1.1 | The network isn't learning | The weights aren't moving. Check gap 2 |
| `AttributeError: 'bool' object has no attribute 'mean'` | You compared one thing, not the whole list | Compare the whole list of guesses with the whole list of answers |

## Self-check

1. What changes during training?
2. The loss jumps up and down. What do you try first?

<details><summary>Answers</summary>

1. The weights.
2. A smaller learning rate.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Be a network with friends. Each one checks one clue on a picture and says a number. The last one adds them up.

## Your win

**You trained a neural network.** Next: why it wants a gaming chip.

Go to **[Lesson 4: Why AI Needs GPUs](../lesson-04-why-ai-needs-gpus/README.md)**.

---

📚 Part of **ML and GPUs for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
