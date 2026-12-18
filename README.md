![Project banner](assets/task-manager-banner.svg)

# Python CLI Task Manager

## Overview
A beginner-friendly command-line project for adding, organizing and tracking daily tasks, with a separate progress analyzer. **Technology:** Python 3 standard library only.

![Workflow](assets/workflow.svg)

## Features
![Categories and features](assets/task-management.svg)

**Task Manager**
- Add tasks with a unique ID, category and `Pending` status
- Display, search (ID or partial title), update and delete tasks
- Filter by category and count total, pending and completed tasks

**Progress Analyzer**
- Validated task collection
- Totals, category counts, completion percentage, pending and completed lists

## Project Structure
```text
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
├── assets/
│   ├── task-manager-banner.svg
│   ├── workflow.svg
│   ├── progress-report.svg
│   └── task-management.svg
└── .gitignore
```

## Program Descriptions
**`task_manager.py`** is an interactive menu that runs until you choose Exit. Tasks are stored in memory and cleared on exit.

**`task_summary_analyzer.py`** collects its own tasks and prints a report. It does not use Program 1.

![Progress report example](assets/progress-report.svg)

Completion Percentage = (Completed Tasks / Total Tasks) × 100. With zero tasks it shows 0.00%.

## Python Concepts Used
| Concept | Use in this project |
|---|---|
| Variables and data types | Strings, integers, floats |
| `input()`, `print()`, f-strings | Interaction and formatted output |
| Conditionals, `for`, `while` | Menu, validation, going through tasks |
| Functions, parameters, return values | One function per job |
| Local and global scope | `tasks` and `next_id` are global in Program 1 |
| `strip()`, `title()`, `lower()` | Cleaning and matching text |
| Lists: `append()`, `remove()`, `len()` | Managing tasks |
| Tuples and dictionaries | Fixed options and task records |
| Searching and filtering | ID, title, category and status |
| `try` / `except` | Bad numbers and Ctrl+C |

## Installation and Requirements
Python 3.6 or newer. No external libraries. Check your installation with `python --version` (or `python3 --version`).

## How to Run Both Programs
Run each from the project folder. They are independent.
```bash
python task_manager.py
python task_summary_analyzer.py
```

## Sample Input and Output
### Program 1
```text
===== TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 1
Task title: Read book
Task description: Chapter 3

Category:
  1. Study
  2. Work
  3. Personal
  4. Health
Enter number or name: Study
Task added with ID 1.

===== TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 7
Total tasks     : 1
Pending tasks   : 1
Completed tasks : 0

===== TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 8
Goodbye!
```
### Program 2
```text
How many tasks do you want to analyze? 2

--- Task 1 ---
Task title: Gym session
Category (Study/Work/Personal/Health): Health
Status (Pending/Completed): Completed

--- Task 2 ---
Task title: Math homework
Category (Study/Work/Personal/Health): Study
Status (Pending/Completed): Pending

===== SUMMARY REPORT =====
Total tasks     : 2
Completed tasks : 1
Pending tasks   : 1
Completion      : 50.00%

Tasks per category:
  Study    : 1
  Work     : 0
  Personal : 0
  Health   : 1

Pending tasks:
  - Math homework

Completed tasks:
  - Gym session
```

## Unit Cases and Test Cases
Inputs were fed to each program in order and the output was checked.

| ID | Program | Scenario (type) | Input | Expected | Actual | Result |
|---|---|---|---|---|---|---|
| TC01 | `task_manager.py` | Add a valid task (Valid) | 1, Read book, Chapter 3, Study, 8 | Task added with ID 1 | `Task added with ID 1.` | Pass |
| TC02 | `task_manager.py` | Empty task title (Invalid) | 1, (blank), Read, Ch 1, 1, 8 | Rejected, asks again | `This field cannot be empty.` | Pass |
| TC03 | `task_manager.py` | Invalid category (Invalid) | 1, A, B, Sports, 1, 8 | Error, then asks again | `Invalid category.` | Pass |
| TC04 | `task_manager.py` | View empty list (Boundary) | 2, 8 | 'No tasks available' | `No tasks available.` | Pass |
| TC05 | `task_manager.py` | Search existing task (Valid) | 1, Read book, Chapter 3, Study, 3, read, 8 | Task details shown | `Title       : Read book` | Pass |
| TC06 | `task_manager.py` | Search missing task (Invalid) | 1, Read book, Chapter 3, Study, 3, gym, 8 | 'Task not found' | `Task not found.` | Pass |
| TC07 | `task_manager.py` | Update status (Valid) | 1, Read book, Chapter 3, Study, 4, 1, Completed, 8 | Status becomes Completed | `Task 1 marked as Completed.` | Pass |
| TC08 | `task_manager.py` | Delete a task (Valid) | 1, Read book, Chapter 3, Study, 5, 1, 2, 8 | Task removed | `Task 1 deleted successfully.`; `No tasks available.` | Pass |
| TC09 | `task_manager.py` | Delete unknown ID (Invalid) | 5, abc, 8 | Error message | `Invalid or unavailable task ID.` | Pass |
| TC10 | `task_manager.py` | Invalid menu option (Invalid) | 99, 8 | Error, menu repeats | `Invalid menu choice.` | Pass |
| TC11 | `task_manager.py` | Exit application (Valid) | 8 | Program ends | `Goodbye!` | Pass |
| TC12 | `task_manager.py` | Filter by category (Valid) | 1, Read book, Chapter 3, Study, 6, Health, 8 | Only Health tasks listed (none) | `No tasks in the Health category.` | Pass |
| TC13 | `task_manager.py` | Count tasks (Valid) | 1, Read book, Chapter 3, Study, 7, 8 | Total 1, pending 1 | `Total tasks     : 1`; `Pending tasks   : 1` | Pass |
| TC23 | `task_manager.py` | Empty description (Invalid) | 1, Read, (blank), Ch 1, 1, 8 | Rejected, asks again | `This field cannot be empty.` | Pass |
| TC24 | `task_manager.py` | Partial title search (Valid) | 1, Read book, Chapter 3, Study, 3, boo, 8 | Matching task shown | `Title       : Read book` | Pass |
| TC25 | `task_manager.py` | Search by ID (Valid) | 1, Read book, Chapter 3, Study, 3, 1, 8 | Task 1 shown | `Title       : Read book` | Pass |
| TC26 | `task_manager.py` | Invalid status (Invalid) | 1, Read book, Chapter 3, Study, 4, 1, Done, Pending, 8 | Rejected, asks again | `Invalid status.` | Pass |
| TC14 | `task_summary_analyzer.py` | Multiple valid tasks (Valid) | 2, A, Work, Pending, B, Health, Completed | Total 2 | `Total tasks     : 2` | Pass |
| TC15 | `task_summary_analyzer.py` | Zero tasks (Boundary) | 0 | Message and 0.00% | `No tasks to analyze.`; `Completion      : 0.00%` | Pass |
| TC16 | `task_summary_analyzer.py` | Negative task count (Invalid) | -1, 0 | Rejected, asks again | `Please enter a whole number` | Pass |
| TC17 | `task_summary_analyzer.py` | Empty title (Invalid) | 1, (blank), A, Work, Pending | Error, then asks again | `Task title cannot be empty.` | Pass |
| TC18 | `task_summary_analyzer.py` | Invalid category (Invalid) | 1, A, Gym, Work, Pending | Rejected, asks again | `Invalid category.` | Pass |
| TC19 | `task_summary_analyzer.py` | All completed (Boundary) | 2, A, Work, Completed, B, Study, Completed | 100.00% | `100.00%` | Pass |
| TC20 | `task_summary_analyzer.py` | All pending (Boundary) | 2, A, Work, Pending, B, Study, Pending | 0.00% | `0.00%` | Pass |
| TC21 | `task_summary_analyzer.py` | Mixed statuses (Valid) | 2, A, Work, Completed, B, Study, Pending | 50.00% | `50.00%` | Pass |
| TC22 | `task_summary_analyzer.py` | Same category twice (Valid) | 2, A, Study, Pending, B, Study, Pending | Study: 2 | `Study    : 2` | Pass |
| TC27 | `task_summary_analyzer.py` | Non-numeric task count (Invalid) | two, 0 | Rejected, asks again | `Please enter a whole number` | Pass |
| TC28 | `task_summary_analyzer.py` | Invalid status (Invalid) | 1, A, Work, Done, Pending | Rejected, asks again | `Invalid status.` | Pass |

## Screenshots
To add your own terminal screenshots, create a `screenshots` folder, save the images there and link them here, for example `![Task manager](screenshots/task-manager.png)`.

## Publishing to GitHub
1. Sign in to GitHub, click **+** then **New repository**.
2. Name it `python-cli-task-manager`, add the description below, choose **Public**, leave "Add a README" off, and click **Create repository**.
   > A Python-based command-line task management application featuring task creation, searching, categorization, status tracking, and independent progress analysis.
3. In the project folder run the commands below, using your real username. GitHub may ask you to sign in (browser or personal access token, not your account password).
```bash
git init
git add .
git commit -m "Initial commit: Python CLI Task Manager"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/python-cli-task-manager.git
git push -u origin main
```
4. Refresh the page. Check the file structure, the README and all four images, then copy the repository URL.

## Author Details
- **GitHub Username:** M-AnasShahzad
- **GitHub Repository URL:** https://github.com/M-AnasShahzad/python-cli-task-manager/tree/main
- **Email Address:** anasshahzad590@gmail.com
- **Project Structure:** https://gitdiagram.com/M-AnasShahzad/python-cli-task-manager/tree/main
- **Project Context:** https://gitingest.com/M-AnasShahzad/python-cli-task-manager/tree/main

## Future Improvements
Permanent storage (JSON or SQLite), deadlines, priorities, CSV export and a graphical interface.
