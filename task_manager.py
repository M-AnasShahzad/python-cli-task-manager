"""Program 1: CLI Task Manager (tasks are kept in memory while the program runs)."""

# Tuples hold the fixed options
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")

tasks = []    # global list of task dictionaries
next_id = 1   # global counter, so IDs are never reused


def get_text(prompt):
    """Ask until the user types something that is not empty."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def choose_option(label, options):
    """Show numbered options and return the chosen one."""
    print(f"\n{label}:")
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")
    while True:
        choice = input("Enter number or name: ").strip().title()
        if choice in options:
            return choice
        for number, option in enumerate(options, start=1):
            if choice == str(number):
                return option
        print(f"Invalid {label.lower()}. Please try again.")


def find_by_id(text):
    """Return the task with this ID, or None."""
    try:
        task_id = int(text)
    except ValueError:
        return None
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def show_task(task):
    print(f"\nID          : {task['id']}")
    print(f"Title       : {task['title']}")
    print(f"Description : {task['description']}")
    print(f"Category    : {task['category']}")
    print(f"Status      : {task['status']}")


def add_task():
    global next_id
    title = get_text("Task title: ")
    description = get_text("Task description: ")
    category = choose_option("Category", CATEGORIES)
    tasks.append({"id": next_id, "title": title, "description": description,
                  "category": category, "status": STATUSES[0]})
    print(f"Task added with ID {next_id}.")
    next_id += 1


def display_tasks():
    if not tasks:
        print("No tasks available.")
        return
    for task in tasks:
        show_task(task)


def search_task():
    query = get_text("Enter task ID or title: ")
    match = find_by_id(query)
    if match:
        matches = [match]
    else:
        matches = [t for t in tasks if query.lower() in t["title"].lower()]
    if not matches:
        print("Task not found.")
        return
    for task in matches:
        show_task(task)


def update_status():
    task = find_by_id(input("Enter task ID to update: ").strip())
    if task is None:
        print("Invalid or unavailable task ID.")
        return
    task["status"] = choose_option("Status", STATUSES)
    print(f"Task {task['id']} marked as {task['status']}.")


def delete_task():
    task = find_by_id(input("Enter task ID to delete: ").strip())
    if task is None:
        print("Invalid or unavailable task ID.")
        return
    tasks.remove(task)
    print(f"Task {task['id']} deleted successfully.")


def display_by_category():
    category = choose_option("Category", CATEGORIES)
    matches = [t for t in tasks if t["category"] == category]
    if not matches:
        print(f"No tasks in the {category} category.")
        return
    for task in matches:
        show_task(task)


def count_tasks():
    completed = len([t for t in tasks if t["status"] == "Completed"])
    print(f"Total tasks     : {len(tasks)}")
    print(f"Pending tasks   : {len(tasks) - completed}")
    print(f"Completed tasks : {completed}")


def show_menu():
    print("\n===== TASK MANAGER =====")
    print("1. Add a new task")
    print("2. Display all tasks")
    print("3. Search for a task")
    print("4. Update task status")
    print("5. Delete a task")
    print("6. Display tasks by category")
    print("7. Count tasks")
    print("8. Exit")


def main():
    actions = {"1": add_task, "2": display_tasks, "3": search_task,
               "4": update_status, "5": delete_task,
               "6": display_by_category, "7": count_tasks}
    try:
        while True:
            show_menu()
            choice = input("Enter your choice (1-8): ").strip()
            if choice == "8":
                print("Goodbye!")
                break
            if choice in actions:
                actions[choice]()
            else:
                print("Invalid menu choice. Please enter 1 to 8.")
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")


if __name__ == "__main__":
    main()
