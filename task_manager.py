class Task:
    def __init__(self, task_id, title, deadline, notes, status="Pending"):
        self.task_id = task_id
        self.title = title
        self.deadline = deadline
        self.notes = notes
        self.status = status

    def add_task(tasks, title, deadline, notes):
        task_id = len(tasks) + 1
        task = {
            "task_id": task_id,
            "title": title,
            "deadline": deadline,
            "notes": notes,
            "status": "Pending"
        }
        tasks.append(task)
        return task
   
    def view_tasks(tasks):
        if not tasks:
            print("No tasks available.")
            return
        for task in tasks:
            print("-" * 40)
            print(f"ID: {task['task_id']}")
            print(f"Title: {task['title']}")
            print(f"Deadline: {task['deadline']}")
            print(f"Notes: {task['notes']}")
            print(f"Status: {task['status']}")
    def complete_task(tasks, task_id):
        for task in tasks:
            if int(task["task_id"]) == task_id:
                task["status"] = "Completed"
                return True
        return False

    def delete_task(tasks, task_id):
        for task in tasks:
            if int(task["task_id"]) == task_id:
                tasks.remove(task)
                return True
        return False

    def search_tasks(tasks, keyword):
        results = []

        for task in tasks:
            if keyword.lower() in task["title"].lower():
                results.append(task)
        return results

    def update_task(tasks, task_id, title, deadline, notes):
        for task in tasks:
            if int(task["task_id"]) == task_id:
                    
                    task["title"] = title
                    task["deadline"] = deadline
                    task["notes"] = notes
                    return True
        return False
    def show_statistics(tasks):
        total = len(tasks)
        completed = 0
        for task in tasks:
            if task["status"] == "Completed":
                completed += 1
        pending = total - completed
        print("\n--- STUDY PROGRESS ---")
        print(f"Total tasks: {total}")
        print(f"Completed tasks: {completed}")
        print(f"Pending tasks: {pending}")

        if total > 0:
            percentage = (completed / total) * 100
            print(f"Completion: {percentage:.2f}%")