import json
import os
from task import Task


FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        data = json.load(file)

    return [Task.from_dict(item) for item in data]


def save_tasks(tasks):
    data = [task.to_dict() for task in tasks]

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)