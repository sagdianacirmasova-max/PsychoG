import tkinter as tk
from tkinter import messagebox

# Импорт классов тестов и окна истории
from temperament_test import TemperamentTest
from introvert_test import IntrovertTest
from prof_test import ProfTest
from history_window import HistoryWindow


class MainApp:
    """Главное окно приложения PsychoGuide"""

    def __init__(self, root):
        self.root = root

        # Настройка главного окна
        self.root.title("PsychoGuide")
        self.root.geometry("560x470")
        self.root.resizable(False, False)          # Фиксированный размер

        # Центрируем окно на экране
        self.center_window()

        # Разные варианты сообщений для разнообразия (используется первый)
        self.exit_messages = [
            "Закрыть программу?",
            "Выйти из PsychoGuide?",
            "Завершить работу приложения?"
        ]

        self.create_interface()

    def create_interface(self):
        """Создаёт все элементы интерфейса главного окна"""
        # Заголовок
        title = tk.Label(
            self.root,
            text="PsychoGuide",
            font=("Arial", 25, "bold"),
            fg="#243447"
        )
        title.pack(pady=(28, 6))

        # Подзаголовок
        subtitle = tk.Label(
            self.root,
            text="Небольшой набор психологических тестов",
            font=("Arial", 10),
            fg="#6c757d"
        )
        subtitle.pack(pady=(0, 26))

        # Фрейм для кнопок тестов
        buttons_frame = tk.Frame(self.root)
        buttons_frame.pack()

        # Кнопка теста на темперамент
        temperament_btn = tk.Button(
            buttons_frame,
            text="Тест на темперамент",
            font=("Arial", 12),
            width=28,
            height=2,
            bg="#df5b57",            # Красный
            fg="white",
            activebackground="#cb4f4b",
            activeforeground="white",
            cursor="hand2",
            relief="flat",
            command=self.open_temperament_test
        )
        temperament_btn.pack(pady=6)

        # Кнопка теста на интроверсию/экстраверсию
        introvert_btn = tk.Button(
            buttons_frame,
            text="Интроверт или экстраверт",
            font=("Arial", 12),
            width=28,
            height=2,
            bg="#4c8bf5",            # Синий
            fg="white",
            activebackground="#3f79d8",
            activeforeground="white",
            cursor="hand2",
            relief="flat",
            command=self.open_introvert_test
        )
        introvert_btn.pack(pady=6)

        # Кнопка профориентационного теста
        prof_btn = tk.Button(
            buttons_frame,
            text="Профориентационный тест",
            font=("Arial", 12),
            width=28,
            height=2,
            bg="#3fb97c",            # Зелёный
            fg="white",
            activebackground="#36a46d",
            activeforeground="white",
            cursor="hand2",
            relief="flat",
            command=self.open_prof_test
        )
        prof_btn.pack(pady=6)

        # Разделительная линия
        line = tk.Frame(
            self.root,
            height=2,
            bg="#d6d9dd"
        )
        line.pack(fill="x", padx=35, pady=24)

        # Фрейм для дополнительных кнопок
        extra_frame = tk.Frame(self.root)
        extra_frame.pack()

        # Кнопка открытия истории результатов
        history_btn = tk.Button(
            extra_frame,
            text="Открыть историю результатов",
            font=("Arial", 11),
            width=28,
            bg="#8d98a3",
            fg="white",
            activebackground="#7a858f",
            activeforeground="white",
            cursor="hand2",
            relief="flat",
            command=self.open_history
        )
        history_btn.pack(pady=5)

        # Кнопка выхода из приложения
        exit_btn = tk.Button(
            extra_frame,
            text="Выход",
            font=("Arial", 11),
            width=28,
            bg="#6f7881",
            fg="white",
            activebackground="#5f6770",
            activeforeground="white",
            cursor="hand2",
            relief="flat",
            command=self.exit_app
        )
        exit_btn.pack(pady=5)

        # Футер (нижний колонтитул)
        footer = tk.Label(
            self.root,
            text="PsychoGuide • локальная версия",
            font=("Arial", 8),
            fg="#9aa0a6"
        )
        footer.pack(side="bottom", pady=12)

    def center_window(self):
        """Центрирует окно на экране"""
        self.root.update_idletasks()

        width = 560
        height = 470

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        pos_x = (screen_w // 2) - (width // 2)
        pos_y = (screen_h // 2) - (height // 2)

        self.root.geometry(
            f"{width}x{height}+{pos_x}+{pos_y}"
        )

    # Методы-обёртки для открытия тестов
    def open_temperament_test(self):
        self.open_test_window(TemperamentTest)

    def open_introvert_test(self):
        self.open_test_window(IntrovertTest)

    def open_prof_test(self):
        self.open_test_window(ProfTest)

    def open_test_window(self, test_class):
        """Открывает окно теста и скрывает главное окно"""
        self.root.withdraw()          # Скрываем главное окно

        # Создаём дочернее окно для теста
        new_window = tk.Toplevel(self.root)
        test_class(new_window, self.on_test_close)

    def open_history(self):
        """Открывает окно истории результатов"""
        HistoryWindow(self.root)

    def on_test_close(self):
        """Возвращает главное окно после закрытия теста"""
        self.root.deiconify()         # Показываем главное окно

    def exit_app(self):
        """Подтверждение выхода и закрытие приложения"""
        answer = messagebox.askyesno(
            "Выход",
            self.exit_messages[0]     # "Закрыть программу?"
        )
        if answer:
            self.root.destroy()


# Точка входа в приложение
if __name__ == "__main__":
    root = tk.Tk()
    MainApp(root)
    root.mainloop()