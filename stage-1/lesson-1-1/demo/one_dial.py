"""The smallest model there is: one dial. It learns that the answer is about 3 times the question."""
questions, answers = [1, 2, 3, 4], [3, 6, 9, 12]
dial, step_size = 0.0, 0.02

for step in range(1, 7):
    wrong = [dial * q - a for q, a in zip(questions, answers)]
    loss = sum(w * w for w in wrong) / len(wrong)
    print(f"step {step}: dial {dial:.2f}  loss {loss:.2f}")
    push = sum(2 * w * q for w, q in zip(wrong, questions)) / len(wrong)
    dial -= step_size * push
