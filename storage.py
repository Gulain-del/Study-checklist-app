import csv

def save_tasks(tasks):
    with open("tasks.csv", "w", newline="") as file:
        fieldnames = ["task_id", "title", "deadline", "notes", "status"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(tasks)

def load_tasks():
    tasks = []
    try:
        with open("tasks.csv", "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                tasks.append(row)
    except FileNotFoundError:
        pass