import tkinter as tk
import storage
import datetime

class TodoApp:

    def __init__(self, root: tk.Tk) -> None:
       self.root = root
       self.root.title('To Do List')
       self.tasks_ids: list[int] = []

       self.build_widgets()
       self.refresh_tasks()

    def build_widgets(self) -> None:
        self.task_entry = tk.Entry(self.root)
        self.task_entry.grid(row=0,column=0)

        self.add_button = tk.Button(self.root, text='Add task', command= self.add_task)
        self.add_button.grid(row=0, column=1)

        self.root.columnconfigure(0, weight=1)
        self.task_container = tk.Frame(self.root)
        self.task_container.grid(row=1, column=0, columnspan=2, sticky='nsew')
        self.task_container.columnconfigure(0, weight=1)

    def mark_done(self, task_id:int) -> None:
        storage.update_status(task_id, True)
        self.refresh_tasks()

    def delete(self, task_id:int) -> None:
        storage.delete_task(task_id)
        self.refresh_tasks()

    def add_task(self) -> None:
        task_text = self.task_entry.get()
        if not task_text:
            return
        storage.add_task(task_text)
        self.task_entry.delete(0, tk.END)
        self.refresh_tasks()

    def refresh_tasks(self) -> None:
        for widget in self.task_container.winfo_children():
            widget.destroy()
        self.tasks_ids.clear()

        data = storage.load_data()
        tasks = data.get("tasks", [])

        for row_idx, item in enumerate(tasks):
            self.tasks_ids.append(item["id"])
            status = "Done" if item.get("done") else "To do"
            raw_time = item.get("time")
            dt = datetime.datetime.fromisoformat(raw_time)
            formatted_time = dt.strftime("%d/%m/%Y")
            text = f"{item['task']} - {status}\n{formatted_time}"

            label = tk.Label(self.task_container, text=text, anchor="w", justify="left")
            label.grid(row=row_idx, column=0, sticky="ew", padx=5, pady=2)

            delete_button = tk.Button(self.task_container, text='Delete task', command= lambda task_id=item["id"]: self.delete(task_id))
            delete_button.grid(row=row_idx, column=2)

            done_button = tk.Button(self.task_container, text='Mark as done', command= lambda task_id=item["id"]: self.mark_done(task_id))
            done_button.grid(row=row_idx, column=1)
