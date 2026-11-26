# =========================== To-Do List Manager ===========================

tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("No tasks yet")
        return False

    print("\n=========== My To-Do List ===========")
    for i in range(len(tasks)):
        if tasks[i]["done"]:
            status = "x"
        else:
            status = " "
        print(f"{i + 1}. [{status}] {tasks[i]['title']}")
    print("=====================================")
    return True


# Main Program Loop
while True:
    print("\n--------- TO-DO LIST MANAGER ---------")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark done")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose: ").strip()

    # 1. CREATE - Add a new task
    if choice == "1":
        title = input("Task: ").strip()
        if title == "":
            print("Task can't be empty")
        else:
            tasks.append({"title": title, "done": False})
            print("Task added!")

    # 2. READ - View all tasks
    elif choice == "2":
        show_tasks()

    # 3. UPDATE - Mark a task as done
    elif choice == "3":
        if show_tasks():
            num_input = input("Task number: ").strip()
            if num_input.isdigit():
                number = int(num_input)
                if 1 <= number <= len(tasks):
                    index = number - 1
                    tasks[index]["done"] = True
                    print(f"Marked as done: {tasks[index]['title']}")
                else:
                    print("Invalid task number")
            else:
                print("Invalid task number")

    # 4. DELETE - Remove a task
    elif choice == "4":
        if show_tasks():
            num_input = input("Task number: ").strip()
            if num_input.isdigit():
                number = int(num_input)
                if 1 <= number <= len(tasks):
                    index = number - 1
                    removed_task = tasks.pop(index)
                    print(f"Deleted: {removed_task['title']}")
                else:
                    print("Invalid task number")
            else:
                print("Invalid task number")

    # 5. EXIT - Count done & pending, print summary and break
    elif choice == "5":
        done_count = 0
        pending_count = 0

        for task in tasks:
            if task["done"]:
                done_count += 1
            else:
                pending_count += 1

        print(f"Done: {done_count}  Pending: {pending_count}")
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1 to 5.")