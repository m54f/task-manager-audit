class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title, description=""):
        if not title:
            raise ValueError("Title cannot be empty")
        task = {"id": len(self.tasks) + 1, "title": title, "description": description, "done": False}
        self.tasks.append(task)
        return task

    def get_task(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None

    def complete_task(self, task_id):
        task = self.get_task(task_id)
        if task:
            task["done"] = True
            return task
        return None