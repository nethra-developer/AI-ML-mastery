scores = [70, 85, 90, 60, 95]
total = 0
best = 0

for score in scores:
    total += score
    print(score)
    if score > best:
        best = score

print(f"Total: {total}")

average = total / len(scores)
print(f"Average: {average}")

print (f"Highest : {best}")


