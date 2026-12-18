"""Unit 3 Project sample solution: To-Do List Manager."""

tasks = []   # each task is a dictionary, like {"title": "Buy milk", "done": False}

print("Commands: add, list, done, remove, quit")

while True:
    command = input("Command: ").strip().lower()

    if command == "add":
        title = input("Task: ").strip()
        already_there = False
        for task in tasks:
            if task["title"].lower() == title.lower():
                already_there = True

        if title == "":
            print("Task can't be empty.")
        elif already_there:
            print("That task is already on the list.")
        else:
            tasks.append({"title": title, "done": False})
            print(f"Added: {title}")

    elif command == "list":
        if len(tasks) == 0:
            print("No tasks yet.")
        for number, task in enumerate(tasks, start=1):
            if task["done"]:
                box = "[x]"
            else:
                box = "[ ]"
            print(f"{number}. {box} {task['title']}")

    elif command == "done" or command == "remove":
        answer = input("Task number: ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(tasks):
            index = int(answer) - 1
            if command == "done":
                tasks[index]["done"] = True
                print(f"Completed: {tasks[index]['title']}")
            else:
                removed = tasks.pop(index)
                print(f"Removed: {removed['title']}")
        else:
            print("No task with that number.")

    elif command == "quit":
        completed = 0
        for task in tasks:
            if task["done"]:
                completed += 1
        print(f"You completed {completed} of {len(tasks)} tasks.")
        print("Goodbye!")
        break

    else:
        print("Unknown command.")
