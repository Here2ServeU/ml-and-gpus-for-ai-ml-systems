"""Read a saved nvidia-smi report, and say what each GPU is up to."""
import re

report = open("data/nvidia-smi.txt", encoding="utf-8").read()
print(report)
for number, used, total, busy in re.findall(r"\|\s+(\d)  .*?(\d+)MiB / (\d+)MiB\s+\|\s+(\d+)%", report):
    full, busy = int(used) / int(total), int(busy)
    if full > 0.8 and busy < 20:
        note = "full but idle. Is it waiting for data?"
    elif full < 0.05:
        note = "empty. You may be paying for nothing"
    else:
        note = "working hard"
    print(f"GPU {number}: {full:.0%} full, {busy}% busy -> {note}")
