name = "  Arn:aws:s3:::My-Bucket  "
age = 30
isactive = True
score = 12.3
prices = [12.5, 8.0, 15.25, 9.75]
ids = ["i-1", "i-2", "i-1", "i-3", "i-2"]
instance = {"id": "i-0abc", "type": "t3.micro", "tags": ["dev", "batch"], "running": True}
print(instance["type"])        # dict lookup by key
print(instance["tags"][0])     # list index, starting at 0
print(type(instance["running"]))  # <class 'bool'>
#1
print(type(name))
print(type(age))
print(type(isactive))
print(type(score))
print(type(prices))
print(type(ids))
print(type(instance))
#2
cleaned = name.strip()
cleaned = cleaned.lower()
parts = cleaned.split(":")
bucket_name = parts[-1]
print(bucket_name)
#3
total_price = sum(prices)
print(total_price)
avg_price = total_price / len(prices)
print(avg_price)
highest_price = max(prices)
print(highest_price)
#4
instance["region"] = "eu-central-1"
instance["tags"].remove("batch")
print(instance)
#5
for index, tag in enumerate(instance["tags"]):
    print(f"{index}: {tag}")

#6
unique_ids = []
for item in ids:
    if item not in unique_ids:
        unique_ids.append(item)
print(unique_ids)