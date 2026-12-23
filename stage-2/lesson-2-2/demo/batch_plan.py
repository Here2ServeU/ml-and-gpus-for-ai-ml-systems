"""Will this batch fit? Raise BATCH until the plan fails."""
GPU_GB, MODEL_GB, EACH_EXAMPLE_GB = 24, 14.0, 0.5
BATCH = 8

needed = MODEL_GB + BATCH * EACH_EXAMPLE_GB
print(f"batch {BATCH}: needs {needed:.1f} of {GPU_GB} GB")
print("fits" if needed <= GPU_GB else "FAILS: out of memory")
