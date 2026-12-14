import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Sorry I'm late — my neighbor's toddler escaped in just a diaper and I had to chase him two blocks before his mom even noticed.")
