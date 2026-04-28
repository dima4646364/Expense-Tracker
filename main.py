import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

class ExpenseApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Учёт расходов")
        self.data_file = "expenses.json"
        self.expenses = self.load_data()

        # Интерфейс ввода
        frame_input = tk.LabelFrame(root, text="Добавить расход", padx=10, pady=10)
        frame_input.pack(padx=10, pady=5, fill="x")

        tk.Label(frame_input, text="Сумма:").grid(row=0, column=0)
        self.ent_amount = tk.Entry(frame_input)
        self.ent_amount.grid(row=0, column=1)

        tk.Label(frame_input, text="Категория:").grid(row=0, column=2)
        self.cb_category = ttk.Combobox(frame_input, values=["Еда", "Транспорт", "Развлечения", "Прочее"])
        self.cb_category.grid(row=0, column=3)

        tk.Label(frame_input, text="Дата (ГГГГ-ММ-ДД):").grid(row=0, column=4)
        self.ent_date = tk.Entry(frame_input)
        self.ent_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.ent_date.grid(row=0, column=5)

        btn_add = tk.Button(frame_input, text="Добавить расход", command=self.add_expense)
        btn_add.grid(row=0, column=6, padx=5)

        # Интерфейс таблицы и фильтров
        frame_filter = tk.Frame(root, padx=10)
        frame_filter.pack(fill="x")
        
        tk.Label(frame_filter, text="Фильтр Категория:").pack(side="left")
        self.flt_cat = ttk.Combobox(frame_filter, values=["Все", "Еда", "Транспорт", "Развлечения", "Прочее"])
        self.flt_cat.current(0)
        self.flt_cat.pack(side="left")
        self.flt_cat.bind("<<ComboboxSelected>>", lambda e: self.update_table())

        # Таблица
        self.tree = ttk.Treeview(root, columns=("Сумма", "Категория", "Дата"), show='headings')
        self.tree.heading("Сумма", text="Сумма")
        self.tree.heading("Категория", text="Категория")
        self.tree.heading("Дата", text="Дата")
        self.tree.pack(padx=10, pady=5, fill="both", expand=True)

        # Итоговая сумма
        self.lbl_total = tk.Label(root, text="Итого: 0", font=("Arial", 12, "bold"))
        self.lbl_total.pack(pady=5)

        self.update_table()

    def add_expense(self):
        amount = self.ent_amount.get()
        category = self.cb_category.get()
        date_str = self.ent_date.get()

        # Валидация
        try:
            amount = float(amount)
            if amount <= 0: raise ValueError
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Ошибка", "Проверьте корректность суммы (>0) и формата даты (ГГГГ-ММ-ДД)")
            return

        self.expenses.append({"amount": amount, "category": category, "date": date_str})
        self.save_data()
        self.update_table()
        self.ent_amount.delete(0, tk.END)

    def update_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        total = 0
        filter_cat = self.flt_cat.get()

        for item in self.expenses:
            if filter_cat == "Все" or item['category'] == filter_cat:
                self.tree.insert("", "end", values=(item['amount'], item['category'], item['date']))
                total += item['amount']
        
        self.lbl_total.config(text=f"Итого за период: {total:.2f}")

    def save_data(self):
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(self.expenses, f, ensure_ascii=False)

    def load_data(self):
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except: return []

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseApp(root)
    root.mainloop()
