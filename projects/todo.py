tasks = []

while True:
    print("1. Add task")
    print("2. View tasks")  
    print("3. Mark done")  
    print("4. Delete task")  
    print("5. Exit")

    choice = input("Choose: ")

    # 1. Add task
    if choice == "1":
        title = input("Task: ")
        if title == "":
            print("Task can't be empty")
        else:
            tasks.append({"title": title, "done": False})
            print("Task added!")

    # 2. View tasks
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet")
        else:
            for i in range(len(tasks)):
                mark = "x" if tasks[i]["done"] else " "
                print(f"{i + 1}. [{mark}] {tasks[i]['title']}")

    # 3. Mark done
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks yet")
        else:
            for i in range(len(tasks)):
                mark = "x" if tasks[i]["done"] else " "
                print(f"{i + 1}. [{mark}] {tasks[i]['title']}")

            num = int(input("Task number: "))
            if 1 <= num <= len(tasks):
                tasks[num - 1]["done"] = True
                print(f"Marked as done: {tasks[num - 1]['title']}")
            else:
                print("Invalid task number")

    # 4. Delete task
    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks yet")
        else:
            for i in range(len(tasks)):
                mark = "x" if tasks[i]["done"] else " "
                print(f"{i + 1}. [{mark}] {tasks[i]['title']}")

            num = int(input("Task number: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"Deleted: {removed['title']}")
            else:
                print("Invalid task number")

    # 5. Exit
    elif choice == "5":
        done = 0
        pending = 0
        for t in tasks:
            if t["done"]:
                done += 1
            else:
                pending += 1

        print(f"Done: {done}  Pending: {pending}")
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1 to 5")