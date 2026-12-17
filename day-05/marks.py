marks = {"Ann" : 72, "Bob" : 55, "Cy" : 90, "Dan" : 30}

total = 0
best_mark = 0
best_name = ""

for name in marks:
    total += marks[name]
    if marks[name] < 40:
        continue
    print(name, marks[name]) 
    if marks[name] > best_mark:
        best_mark = marks[name]
        best_name = name
        

average = total / len(marks)
print(f"Average: {average}")
print(f"Best student: {best_name} with mark {best_mark}")