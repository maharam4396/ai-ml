def clean_bucket_name(arn):
    """Clean an S3 bucket ARN and return its bucket name."""
    arn = arn.strip().lower()
    return arn.split(":")[-1]


def unique(items):
    """Return unique items while preserving their original order."""
    unique_items = []
    seen = set()

    for item in items:
        if item not in seen:
            unique_items.append(item)
            seen.add(item)

    return unique_items


if __name__ == "__main__":
    print(clean_bucket_name("  Arn:aws:s3:::My-Bucket  "))
    print(unique([3, 1, 3, 2, 1]))


def describe(instance):
    return f"{instance['id']} ({instance['type']}) in {instance['region']}"

def count_by_type(instances):
    counts = {}

    for instance in instances:
        instance_type = instance["type"]
        counts[instance_type] = counts.get(instance_type, 0) + 1

    return counts