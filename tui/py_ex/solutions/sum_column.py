total = 0
with open("nums.txt") as f:
    for line in f:
        total += float(line)
print(total)
