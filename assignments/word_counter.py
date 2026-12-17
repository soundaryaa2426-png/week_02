import os

filename = os.path.join(os.path.dirname(__file__), "sample.txt")

with open(filename, "r") as file:
    text = file.read()

words = text.split()
lines = text.splitlines()
characters = len(text)

print("Total words:", len(words))
print("Total lines:", len(lines))
print("Total characters:", characters)