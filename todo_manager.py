from storage import load_tasks, save_tasks
from task import Task


class TodoManager:
    def __init__(self):
        self.tasks = load_tasks()

    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)
        save_tasks(self.tasks)

    def show_tasks(self):
        if not self.tasks:
            print("当前没有任务。")
            return

        for index, task in enumerate(self.tasks, start=1):
            print(f"{index}. {task}")

    def mark_task_done(self, index):
        if index < 1 or index > len(self.tasks):
            print("任务编号无效。")
            return

        self.tasks[index - 1].mark_done()
        save_tasks(self.tasks)
        print("任务已标记为完成。")

    def delete_task(self, index):
        if index < 1 or index > len(self.tasks):
            print("任务编号无效。")
            return

        removed_task = self.tasks.pop(index - 1)
        save_tasks(self.tasks)
        print(f"已删除任务：{removed_task.title}")