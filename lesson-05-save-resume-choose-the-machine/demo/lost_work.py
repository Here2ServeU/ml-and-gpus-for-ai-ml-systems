"""The power goes out at step 70. Set SAVE_EVERY to 20, and run it again."""
SAVE_EVERY = None
saved = 0
for step in range(1, 71):
    if SAVE_EVERY and step % SAVE_EVERY == 0:
        saved = step
print("power cut at step 70")
print(f"you start again from step {saved}, so you lost {70 - saved} steps")
