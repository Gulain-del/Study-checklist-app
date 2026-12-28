class Task:
    def __init__(self, task_id, title, deadline, notes):
        self.task_id = task_id
        self.title = title
        self.deadline = deadline
        self.notes = notes
        self.status = "Pending"
    
    def mark_completed(self):
        self.status = "Completed"