import json
from helpers import describe, count_by_type

with open("instances.json", "r", encoding="utf-8") as f:
    instances = json.load(f)

# Test describe()
print(describe(instances[0]))

# Save summary.json
counts = count_by_type(instances)

with open("summary.json", "w", encoding="utf-8") as f:
    json.dump(counts, f, indent=2)

# Create report.txt
with open("report.txt", "w", encoding="utf-8") as f:
    for instance in instances:
        f.write(describe(instance) + "\n")