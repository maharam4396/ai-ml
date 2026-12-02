

def clean_bucket_name(arn):
    """Return the clean bucket name"""
    arn = arn.strip()
    arn = arn.lower()
    arn = arn.split(":")[-1]
    return arn
print(clean_bucket_name("  Arn:aws:s3:::My-Bucket  "))
print(clean_bucket_name("arn:aws:s3:::data-lake"))

def find_avg(numbers):
    """Return the average of a list of numbers. Raise ValueError if empty."""
    total = sum(numbers)
    no_of = len(numbers)

    if no_of == 0:
        raise ValueError("Cannot calculate average of an empty list")

    avg = total / no_of
    return avg


print(find_avg([10, 20, 30]))

try:
    print(find_avg([]))
except ValueError as error:
    print(f"Error: {error}")

print("Program continues!")
#3
def get_cost(instance, default =None):
    """returns the cost if the "cost" key exists and default if it doesn't."""
    return instance.get("cost", default)

instance1 = {"id": "i-123", "cost": 25}
instance2 = {"id": "i-456"}
print(get_cost(instance1))
print(get_cost(instance2))
print(get_cost(instance2, default=0))

#4
def describe(instance):
    instance["id"]
    instance["type"]
    instance["region"]
    combine = f"{instance['id']} ({instance['type']}) in {instance['region']}"
    return combine

instance = {
    "id": "i-0abc",
    "type": "t3.micro",
    "region": "eu-central-1"
}

print(describe(instance))

#5
def unique(items):
    """Returns the unique items in their original order"""
    unique_items = []
    seen = set()
    for item in items:
        if item not in seen:
            unique_items.append(item)
            seen.add(item)
        
    return unique_items

ids = ["i-123", "i-456", "i-123", "i-789", "i-456"]

print(unique(ids))
print(unique([3, 1, 3, 2, 1]))