import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json


class GitHubUserApp(tk.Tk):
    """GUI приложение для получения данных пользователя GitHub."""

    def __init__(self):
        super().__init__()
        self.title("Короткий Глеб Сергеевич - GitHub API")
        self.geometry("500x400")

        self.create_widgets()

    def create_widgets(self):
        """Создаёт виджеты интерфейса."""
        frame = ttk.Frame(self, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Введите имя репозитория/пользователя:").pack(anchor="w")

        self.repo_entry = ttk.Entry(frame, width=40)
        self.repo_entry.pack(fill="x", pady=5)
        self.repo_entry.insert(0, "microsoft")

        ttk.Button(frame, text="Получить данные", command=self.fetch_data).pack(pady=10)

        ttk.Label(frame, text="Результат:").pack(anchor="w")

        self.result_text = tk.Text(frame, wrap="word", height=15, font=("Courier", 10))
        self.result_text.pack(fill="both", expand=True)

    def fetch_data(self):
        """Получает данные пользователя с GitHub API."""
        username = self.repo_entry.get().strip()

        if not username:
            messagebox.showerror("Ошибка", "Введите имя репозитория!")
            return

        try:
            url = f"https://api.github.com/users/{username}"
            response = requests.get(url, timeout=10)

            if response.status_code == 200:
                data = response.json()

                result = {
                    "company": data.get("company"),
                    "created_at": data.get("created_at"),
                    "email": data.get("email"),
                    "id": data.get("id"),
                    "name": data.get("name"),
                    "url": data.get("url"),
                }

                self.result_text.delete("1.0", tk.END)
                self.result_text.insert("1.0", json.dumps(result, indent=2, ensure_ascii=False))

                filename = f"{username}_data.json"
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(result, f, indent=2, ensure_ascii=False)

                messagebox.showinfo("Успех", f"Данные сохранены в {filename}")

            elif response.status_code == 404:
                messagebox.showerror("Ошибка", f"Пользователь '{username}' не найден!")
            else:
                messagebox.showerror("Ошибка", f"Ошибка API: {response.status_code}")

        except requests.exceptions.RequestException as e:
            messagebox.showerror("Ошибка", f"Ошибка подключения:\n{e}")


if __name__ == "__main__":
    app = GitHubUserApp()
    app.mainloop()
