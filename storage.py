import json
import datetime
from pathlib import Path

current_folder = Path(__file__).resolve().parent
path = current_folder/'tasks.json'

def id():
    data = load_data()
    tasks = data.get('tasks', [])
    list_id = [u["id"] for u in tasks]

    if not list_id:
        new_id = 1
    else:
        new_id = max(list_id) + 1

    return new_id

def load_data() -> dict:

    if path.exists() and path.stat().st_size > 0:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            data = {"tasks": []}
    else:
        data = {"tasks": []}

    print(f'Loaded data:\n{data}')
    return data

def add_task(task) -> None:
    
    data = load_data()
    task_id = id()
    now = datetime.datetime.now().isoformat()

    new_task = dict(id=task_id, time=now, task=task, done= False)

    data.setdefault("tasks", []).append(new_task)

    print(f'Added task:\n{new_task}')
    save_data(data)

def save_data(data) -> None:
    
    path.write_text(
        json.dumps(data, indent=4, ensure_ascii=False), encoding="utf-8"
    )

    print(f'Saved data:\n{data}')

def update_status(target_id, new_status) -> None:

    data = load_data()
    tasks = data.get('tasks', [])

    for task in tasks:
        if task["id"] == target_id:
            task["done"] = new_status
            break

    save_data(data)

def delete_task(target_id) -> None:

    data = load_data()
    tasks = data.get('tasks', [])

    for task in tasks:
        if task["id"] == target_id:
            tasks.remove(task)
            break

    save_data(data)