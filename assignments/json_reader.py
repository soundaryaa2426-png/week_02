import json
import os

filename = os.path.join(os.path.dirname(__file__), "student.json")

with open(filename, "r") as file:
    data = json.load(file)

print("Student Details:")
print(json.dumps(data, indent=4))