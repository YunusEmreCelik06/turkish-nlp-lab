import csv
import random

with open("data/test.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

random.Random(20261230).shuffle(rows)

for i, row in enumerate(rows, 1):
    row["id"] = f"blind-{i:03d}"

with open("data/test_blind.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "text", "intent"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Shuffled dataset created: {len(rows)} examples")
