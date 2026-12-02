import json
from pathlib import Path

current_folder = Path(__file__).resolve().parent
path = current_folder/'tasks.json'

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
    id = len(data["tasks"]) + 1
    new_task = dict(id=id, task=task, done= False)

    data.setdefault("tasks", []).append(new_task)

    print(f'Added task:\n\{new_task}')
    save_data(data)

def save_data(data) -> None:
    
    path.write_text(
        json.dumps(data, indent=4, ensure_ascii=False), encoding="utf-8"
    )

    print(f'Saved data:\n{data}')

add_task("prova")