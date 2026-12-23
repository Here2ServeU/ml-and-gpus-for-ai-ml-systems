# Lesson 2.1: A Small Neural Network

**Stage 2: Deep Learning and the Chip** · 25 minutes · free, on a normal laptop. No GPU needed

> **Core idea:** Small steps, stacked in layers.

**Remember this?** Which set picks the best model? *(The validation set, not the test set.)*

## The story

To tell a cat from a dog, one friend checks the ears, one checks the nose, and one checks the tail. A last
friend listens to all three and decides.

## The three steps

| Step | What you do |
|---|---|
| **1.** | Stack the layers |
| **2.** | Run it forward to get a guess |
| **3.** | Send the error back and adjust |

## New words

| Word | Plain words |
|---|---|
| **Neural network** | Layers of small math steps |
| **Weight** | A number the model adjusts |
| **Layer** | One row of steps |
| **Epoch** | One pass through all the data |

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

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/one_layer.py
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

## 2. Forward and Back (5 min)

Get a pencil. Here is one guess and one correction, with a single weight:

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/one_correction.py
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

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/pictures.py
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
python stage-2/lesson-2-1/demo/too_fast.py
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

1. Open `stage-2/lesson-2-1/demo/too_fast.py`. Change `RATE = 0.2` to `RATE = 1.1`. Save, and run it.
2. The loss goes **up**: 16.0, 23.0, 33.2 and on. Each step jumps over the bottom, and lands higher on the other side.
3. Now try `0.01`. It goes down, but so slowly that you'd wait all day.
4. Put `0.2` back.

When the loss jumps around, try a smaller learning rate first.

## Lab (11 min)

**Your job:** Train a tiny network and save it.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-2/lesson-2-1/practice/tiny_net.py my-work/` | `Copy-Item stage-2/lesson-2-1/practice/tiny_net.py my-work/` |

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

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=2.1` | `python course.py my-check 2.1` |

**You should see:**

```text
Lesson 2.1 - A Small Neural Network
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker loads your saved network and shows it 400 pictures it has never seen.

## Stuck?

| You see | Do this |
|---|---|
| `NameError: name '____' is not defined` | A gap is still there. Search the file for `____` |
| `matmul: ... mismatch` | Put `X` first, then `@`, then the weights |
| The loss stays near 1.1 | The weights aren't moving. Check gap 2 |
| `AttributeError: 'bool' object has no attribute 'mean'` | Compare the whole list of guesses with the whole list of answers |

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

Go to **[Lesson 2.2: Why AI Needs GPUs](../../stage-2/lesson-2-2/README.md)**.

---

📚 Part of **ML and GPUs for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
