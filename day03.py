import json
from helpers import clean_bucket_name, unique

print(clean_bucket_name("arn:aws:s3:::data-lake"))

ids = ["i-123", "i-456", "i-123", "i-789"]
print(unique(ids))

instances = [
     {"id": "i-0abc", "type": "t3.micro", "region": "eu-central-1", "running": True},
     {"id": "i-0def", "type": "t3.micro", "region": "eu-central-1", "running": True},
     {"id": "i-0jkl", "type": "t2.micro", "region": "eu-central-1", "running": False},
     {"id": "i-0mno", "type": "t3.micro", "region": "eu-central-1", "running": False},
]

with open("instances.json", "w", encoding="utf-8") as f:
    json.dump(instances, f, indent=2)

print("Instances saved successfully!")


with open("instances.json", "r", encoding="utf-8") as f:
    instances = json.load(f)

print(instances)
print(type(instances))

print("Total instances:", len(instances))
running_ids = [
    instance["id"]
    for instance in instances
    if instance["running"]
]

print("Running instances:", running_ids)

#4
def count_by_type(instances):
    """Return how many instances there are of each type."""
    counts = {}

    for instance in instances:
        instance_type = instance["type"]

        counts[instance_type] = counts.get(instance_type, 0) + 1

    return counts
result = count_by_type(instances)
print(result)