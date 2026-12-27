tasks = []
while True:
    print("1.Add 2.View 3.Delete 4.Exit")
    c = input("Enter choice: ")
    if c == "1":
        tasks.append(input("Enter task: "))
    elif c == "2":
        for i, t in enumerate(tasks, 1): print(i, t)
    elif c == "3":
        tasks.pop(int(input("Task num: ")) - 1)
    elif c == "4":
        break
# add feature
