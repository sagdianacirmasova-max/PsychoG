import os
import random
import tkinter as tk
from tkinter import messagebox


class HistoryWindow:
    """Окно просмотра сохранённых результатов тестов"""

    def __init__(self, parent):
        self.parent = parent

        # Создаём дочернее окно
        self.window = tk.Toplevel(parent)
        self.window.title("Сохранённые результаты")
        self.window.geometry("560x460")
        self.window.minsize(500, 380)

        # Заголовок окна
        header = tk.Label(
            self.window,
            text="Результаты прошлых прохождений",
            font=("Arial", 15, "bold")
        )
        header.pack(pady=(12, 8))

        # Текстовая область для отображения истории
        self.text_area = tk.Text(
            self.window,
            wrap="word",              # Перенос по словам
            font=("Consolas", 11),    # Моноширинный шрифт для ровных записей
            relief="flat",            # Убираем рамку
            padx=10,
            pady=10
        )
        self.text_area.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=8
        )

        # Панель с кнопками управления
        panel = tk.Frame(self.window)
        panel.pack(pady=(0, 12))

        # Кнопка обновления (перечитать файл)
        tk.Button(
            panel,
            text="Обновить",
            command=self.load_history,
            width=16,
            bg="#3d7eff",
            fg="white",
            activebackground="#346de0",
            activeforeground="white",
            cursor="hand2"
        ).grid(row=0, column=0, padx=5)

        # Кнопка очистки (удалить файл с историей)
        tk.Button(
            panel,
            text="Очистить",
            command=self.clear_history,
            width=16,
            bg="#d9534f",
            fg="white",
            activebackground="#bf4642",
            activeforeground="white",
            cursor="hand2"
        ).grid(row=0, column=1, padx=5)

        # Кнопка закрытия окна
        tk.Button(
            panel,
            text="Закрыть",
            command=self.window.destroy,
            width=16,
            bg="#8a8f98",
            fg="white",
            activebackground="#747982",
            activeforeground="white",
            cursor="hand2"
        ).grid(row=0, column=2, padx=5)

        # Разные варианты сообщений для пустой истории (для разнообразия)
        self.empty_messages = [
            "Здесь пока ничего нет.\n\nПройдите тест хотя бы один раз, чтобы появились записи.",
            "Список результатов сейчас пуст.",
            "Пока нет сохранённых данных.",
        ]

        # Загружаем историю при открытии окна
        self.load_history()

    def get_history_path(self):
        """Возвращает полный путь к файлу results.txt в папке программы"""
        folder = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(folder, "results.txt")

    def load_history(self):
        """Читает файл с результатами и отображает его содержимое"""
        self.text_area.delete("1.0", tk.END)

        history_path = self.get_history_path()

        # Если файла нет — показываем сообщение о пустой истории
        if not os.path.isfile(history_path):
            self.text_area.insert(
                tk.END,
                random.choice(self.empty_messages)
            )
            return

        try:
            with open(history_path, "r", encoding="utf-8") as file:
                data = file.read().strip()

            if data:
                self.text_area.insert(tk.END, data)
            else:
                self.text_area.insert(
                    tk.END,
                    random.choice(self.empty_messages)
                )

        except OSError as error:
            # Ошибка чтения файла (например, недостаточно прав)
            self.text_area.insert(
                tk.END,
                f"Не удалось загрузить файл с результатами.\n\n{error}"
            )

    def clear_history(self):
        """Удаляет файл results.txt после подтверждения пользователя"""
        answer = messagebox.askyesno(
            "Подтверждение",
            "Удалить все сохранённые результаты?"
        )

        if not answer:
            return

        try:
            history_path = self.get_history_path()

            if os.path.exists(history_path):
                os.remove(history_path)

            # Обновляем отображение (теперь история пуста)
            self.load_history()

            done_messages = [
                "История успешно очищена.",
                "Все записи были удалены.",
                "Сохранённые результаты удалены."
            ]

            messagebox.showinfo(
                "Готово",
                random.choice(done_messages)
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Во время удаления возникла проблема:\n\n{error}"
            )