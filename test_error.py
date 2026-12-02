import json

try:
    with open("missing.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    print(data)

except FileNotFoundError:
    print("Error: The requested JSON file was not found.")