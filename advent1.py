import statistics
with open("ids.txt", "r") as file:
    items = [line.strip() for line in file if line.strip()]

counts = {}

for item in items:
    counts[item] = counts.get(item, 0) + 1

for key in counts: 
    if counts[key] == 2:
        print(f"{key} appears only twice.")

