# Come back on day 1, day 7 and day 30

Answer from memory. Then open the answers.

## Day 1

1. What is a baseline for?
2. Training is great and validation is poor. What is it?
3. What changes during training?
4. The model file fits exactly. Is that enough?
5. When is a GPU a waste?

<details><summary>Answers</summary>

1. It shows whether the model learned anything useful.
2. Overfitting.
3. The weights.
4. No. Running it needs extra memory.
5. When the job is small, or the GPU sits idle.
</details>

## Day 7

1. What does a falling loss mean?
2. Which set picks the best model?
3. The loss jumps up and down. What do you try first?
4. Memory is full but use is low. What might that mean?
5. What must a checkpoint hold to resume training?

<details><summary>Answers</summary>

1. The guesses are getting closer to the answers.
2. The validation set, not the test set.
3. A smaller learning rate.
4. The GPU is waiting, often for data.
5. The weights, the optimizer state, and the step number.
</details>

## Day 30

1. Explain guess, measure, adjust with a pencil and one number.
2. Draw the two scores of a model that memorizes.
3. Work out if a 13 billion model at 2 bytes each fits on a 24 GB card.
4. Change `EPOCHS` in your tiny network to 5. What happens to the score?
5. Run `make ready`. Is it still green?
