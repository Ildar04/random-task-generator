import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os

DATA_FILE = "data.json"

class TaskGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("600x500")
        self.load_data()
        self.filter_var = tk.StringVar(value="Все")
        self.create_widgets()
        self.refresh_history_display()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.tasks = data.get("tasks", [])
                self.history = data.get("history", [])
        else:
            self.tasks = [
                {"text": "Прочитать статью по Python", "type": "учёба"},
                {"text": "Сделать зарядку 15 минут", "type": "спорт"},
                {"text": "Написать отчёт для работы", "type": "работа"},
                {"text": "Выучить 10 новых слов", "type": "учёба"},
                {"text": "Пробежка 3 км", "type": "спорт"},
                {"text": "Позвонить клиенту", "type": "работа"}
            ]
            self.history = []

    def save_data(self):
        data = {"tasks": self.tasks, "history": self.history}
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def generate_task(self):
        if not self.tasks:
            messagebox.showwarning("Ошибка", "Нет доступных задач. Добавьте хотя бы одну задачу.")
            return
        chosen = random.choice(self.tasks)
        self.history.append(chosen)
        self.save_data()
        self.refresh_history_display()
        messagebox.showinfo("Сгенерированная задача", f"Задача: {chosen['text']}\nТип: {chosen['type']}")

    def add_task(self):
        text = self.new_task_entry.get().strip()
        task_type = self.type_combobox.get()
        if not text:
            messagebox.showerror("Ошибка", "Текст задачи не может быть пустым.")
            return
        if task_type not in ["учёба", "спорт", "работа"]:
            messagebox.showerror("Ошибка", "Выберите корректный тип задачи (учёба, спорт, работа).")
            return
        for task in self.tasks:
            if task["text"] == text and task["type"] == task_type:
                messagebox.showwarning("Предупреждение", "Такая задача уже существует.")
                return
        self.tasks.append({"text": text, "type": task_type})
        self.save_data()
        self.new_task_entry.delete(0, tk.END)
        messagebox.showinfo("Успех", "Задача добавлена!")

    def refresh_history_display(self):
        self.history_listbox.delete(0, tk.END)
        filter_type = self.filter_var.get()
        for task in self.history:
            if filter_type == "Все" or task["type"] == filter_type:
                self.history_listbox.insert(tk.END, f"{task['text']} [{task['type']}]")

    def clear_history(self):
        if messagebox.askyesno("Очистка", "Удалить всю историю?"):
            self.history = []
            self.save_data()
            self.refresh_history_display()

    def create_widgets(self):
        gen_frame = ttk.LabelFrame(self.root, text="Генерация задачи", padding=10)
        gen_frame.pack(fill="x", padx=10, pady=5)
        ttk.Button(gen_frame, text="Сгенерировать задачу", command=self.generate_task).pack()

        add_frame = ttk.LabelFrame(self.root, text="Добавить новую задачу", padding=10)
        add_frame.pack(fill="x", padx=10, pady=5)
        ttk.Label(add_frame, text="Текст задачи:").grid(row=0, column=0, sticky="w")
        self.new_task_entry = ttk.Entry(add_frame, width=40)
        self.new_task_entry.grid(row=0, column=1, padx=5, pady=2)
        ttk.Label(add_frame, text="Тип:").grid(row=1, column=0, sticky="w")
        self.type_combobox = ttk.Combobox(add_frame, values=["учёба", "спорт", "работа"], state="readonly")
        self.type_combobox.grid(row=1, column=1, padx=5, pady=2)
        self.type_combobox.current(0)
        ttk.Button(add_frame, text="Добавить задачу", command=self.add_task).grid(row=2, column=0, columnspan=2, pady=5)

        filter_frame = ttk.LabelFrame(self.root, text="Фильтр истории по типу", padding=10)
        filter_frame.pack(fill="x", padx=10, pady=5)
        ttk.Radiobutton(filter_frame, text="Все", variable=self.filter_var, value="Все", command=self.refresh_history_display).pack(side="left", padx=5)
        ttk.Radiobutton(filter_frame, text="Учёба", variable=self.filter_var, value="учёба", command=self.refresh_history_display).pack(side="left", padx=5)
        ttk.Radiobutton(filter_frame, text="Спорт", variable=self.filter_var, value="спорт", command=self.refresh_history_display).pack(side="left", padx=5)
        ttk.Radiobutton(filter_frame, text="Работа", variable=self.filter_var, value="работа", command=self.refresh_history_display).pack(side="left", padx=5)

        history_frame = ttk.LabelFrame(self.root, text="История сгенерированных задач", padding=10)
        history_frame.pack(fill="both", expand=True, padx=10, pady=5)
        self.history_listbox = tk.Listbox(history_frame, height=12)
        scrollbar = ttk.Scrollbar(history_frame, orient="vertical", command=self.history_listbox.yview)
        self.history_listbox.configure(yscrollcommand=scrollbar.set)
        self.history_listbox.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        ttk.Button(history_frame, text="Очистить историю", command=self.clear_history).pack(pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskGeneratorApp(root)
    root.mainloop()
