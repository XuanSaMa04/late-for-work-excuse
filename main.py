import os

# One-line entry for make.fun: write the entry text to /output/entry.txt
# No trailing newline: the gate counts characters, so write the line exactly.
LINE = "Sorry I'm late — my alarm, my phone, and my will to live all hit 1% at the same time"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
