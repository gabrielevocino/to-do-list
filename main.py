import tkinter as tk
import ui

def main() -> None:
    root = tk.Tk()
    ui.TodoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()