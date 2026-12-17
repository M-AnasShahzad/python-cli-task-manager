"""Program 2: Task Summary and Progress Analyzer (works on its own)."""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_task_count():
    """Return a whole number that is zero or more."""
    while True:
        try:
            count = int(input("How many tasks do you want to analyze? ").strip())
            if count >= 0:
                return count
        except ValueError:
            pass
        print("Please enter a whole number (0 or more).")


def get_title():
    while True:
        title = input("Task title: ").strip()
        if title:
            return title
        print("Task title cannot be empty.")


def get_choice(label, options):
    while True:
        value = input(f"{label} ({'/'.join(options)}): ").strip().title()
        if value in options:
            return value
        print(f"Invalid {label.lower()}. Please try again.")


def collect_tasks(count):
    tasks = []
    for number in range(1, count + 1):
        print(f"\n--- Task {number} ---")
        tasks.append({"title": get_title(),
                      "category": get_choice("Category", CATEGORIES),
                      "status": get_choice("Status", STATUSES)})
    return tasks


def titles_with_status(tasks, status):
    return [task["title"] for task in tasks if task["status"] == status]


def completion_percentage(completed, total):
    return completed / total * 100 if total else 0.0


def print_list(heading, titles):
    print(f"\n{heading}:")
    if not titles:
        print("  None")
    for title in titles:
        print(f"  - {title}")


def print_report(tasks):
    completed = titles_with_status(tasks, "Completed")
    pending = titles_with_status(tasks, "Pending")
    print("\n===== SUMMARY REPORT =====")
    print(f"Total tasks     : {len(tasks)}")
    print(f"Completed tasks : {len(completed)}")
    print(f"Pending tasks   : {len(pending)}")
    print(f"Completion      : {completion_percentage(len(completed), len(tasks)):.2f}%")
    print("\nTasks per category:")
    for category in CATEGORIES:
        total = len([t for t in tasks if t["category"] == category])
        print(f"  {category:<9}: {total}")
    print_list("Pending tasks", pending)
    print_list("Completed tasks", completed)


def main():
    try:
        count = get_task_count()
        if count == 0:
            print("No tasks to analyze.")
        print_report(collect_tasks(count))
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")


if __name__ == "__main__":
    main()
