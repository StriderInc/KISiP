import tkinter as tk
from tkinter import ttk, messagebox, filedialog


class Application(tk.Tk):
    """GUI приложение с тремя вкладками: калькулятор, чекбоксы, работа с текстом."""

    def __init__(self):
        super().__init__()
        self.title("Короткий Глеб Сергеевич")
        self.geometry("500x400")

        self.create_menu()
        self.create_tabs()

    def create_menu(self):
        """Создаёт меню приложения."""
        menubar = tk.Menu(self)
        self.config(menu=menubar)

        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="Открыть файл", command=self.load_file)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.quit)

    def create_tabs(self):
        """Создаёт 3 вкладки."""
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab1 = ttk.Frame(notebook)
        self.tab2 = ttk.Frame(notebook)
        self.tab3 = ttk.Frame(notebook)

        notebook.add(self.tab1, text="Калькулятор")
        notebook.add(self.tab2, text="Чекбоксы")
        notebook.add(self.tab3, text="Текст")

        self.create_calculator_tab()
        self.create_checkbox_tab()
        self.create_text_tab()

    def create_calculator_tab(self):
        """Вкладка 1: Простой калькулятор."""
        frame = ttk.Frame(self.tab1, padding=20)
        frame.pack(expand=True)

        ttk.Label(frame, text="Первое число:").grid(row=0, column=0, pady=5)
        self.num1 = ttk.Entry(frame, width=15)
        self.num1.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Операция:").grid(row=1, column=0, pady=5)
        self.operation = ttk.Combobox(frame, values=["+", "-", "*", "/"], width=12, state="readonly")
        self.operation.set("+")
        self.operation.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Второе число:").grid(row=2, column=0, pady=5)
        self.num2 = ttk.Entry(frame, width=15)
        self.num2.grid(row=2, column=1, pady=5)

        ttk.Button(frame, text="Вычислить", command=self.calculate).grid(row=3, column=0, columnspan=2, pady=15)

        self.result_label = ttk.Label(frame, text="Результат: ", font=("Arial", 12, "bold"))
        self.result_label.grid(row=4, column=0, columnspan=2)

    def calculate(self):
        """Выполняет расчёт калькулятора."""
        try:
            a = float(self.num1.get())
            b = float(self.num2.get())
            op = self.operation.get()

            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                if b == 0:
                    messagebox.showerror("Ошибка", "Деление на ноль!")
                    return
                result = a / b

            self.result_label.config(text=f"Результат: {result:.2f}")
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректные числа!")

    def create_checkbox_tab(self):
        """Вкладка 2: Три чекбокса."""
        frame = ttk.Frame(self.tab2, padding=20)
        frame.pack(expand=True)

        self.check1 = tk.BooleanVar()
        self.check2 = tk.BooleanVar()
        self.check3 = tk.BooleanVar()

        ttk.Checkbutton(frame, text="Первый", variable=self.check1).pack(anchor="w", pady=5)
        ttk.Checkbutton(frame, text="Второй", variable=self.check2).pack(anchor="w", pady=5)
        ttk.Checkbutton(frame, text="Третий", variable=self.check3).pack(anchor="w", pady=5)

        ttk.Button(frame, text="Показать выбор", command=self.show_selection).pack(pady=20)

    def show_selection(self):
        """Показывает всплывающее окно с выбранными вариантами."""
        selected = []
        if self.check1.get():
            selected.append("первый")
        if self.check2.get():
            selected.append("второй")
        if self.check3.get():
            selected.append("третий")

        if selected:
            messagebox.showinfo("Ваш выбор", f"Вы выбрали: {', '.join(selected)} вариант(ы)")
        else:
            messagebox.showwarning("Внимание", "Вы не выбрали ни одного варианта!")

    def create_text_tab(self):
        """Вкладка 3: Работа с текстом."""
        frame = ttk.Frame(self.tab3, padding=10)
        frame.pack(fill="both", expand=True)

        ttk.Button(frame, text="Загрузить файл", command=self.load_file).pack(pady=10)

        self.text_area = tk.Text(frame, wrap="word", font=("Arial", 11))
        self.text_area.pack(fill="both", expand=True)

    def load_file(self):
        """Загружает текст из файла."""
        filepath = filedialog.askopenfilename(
            title="Выберите файл",
            filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
        )
        if filepath:
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
                self.text_area.delete("1.0", tk.END)
                self.text_area.insert("1.0", content)
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось открыть файл:\n{e}")


if __name__ == "__main__":
    app = Application()
    app.mainloop()
