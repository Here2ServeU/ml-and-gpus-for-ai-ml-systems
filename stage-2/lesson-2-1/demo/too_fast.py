"""Walk down a valley to the lowest point, 0. Change RATE, and watch the loss."""
RATE = 0.2
place = 4.0
for step in range(1, 7):
    print(f"step {step}: loss {place ** 2:.1f}")
    place = place - RATE * 2 * place
