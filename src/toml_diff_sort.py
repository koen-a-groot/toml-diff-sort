import csv
import sys

rows = []
for line in sys.stdin:
    if line.startswith("+") and "=" in line and not line.startswith("+++"):
        k, v = line[1:].split("=", 1)
        rows.append((k.strip(), v.strip()))
writer = csv.writer(sys.stdout)
prev = None
for row in sorted(rows):
    if row != prev:
        writer.writerow(row)
        prev = row