import sys
from collections import Counter

filename = sys.argv[1]
try:
    with open(filename) as f:
        lines = f.readlines()
except FileNotFoundError:
    print("Error: File not found!")
    sys.exit(1)

print("Total lines:", len(lines))

counts = Counter()

for line in lines[1:]:
    fields = line.split()
    if len(fields) > 7:
        key = fields[7]
        counts[key] += 1

print("Top 5:")
for item, n in counts.most_common(5):
    print(item, n)