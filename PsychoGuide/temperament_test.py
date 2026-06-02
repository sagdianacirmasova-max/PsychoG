import datetime
import random
import tkinter as tk
from tkinter import messagebox

from tests_data import (
    TEMPERAMENT_QUESTIONS,      # Список вопросов (текст + веса для 4 типов)
    TEMPERAMENT_NAMES,          # Названия типов: Холерик, Сангвиник, Флегматик, Меланхолик
    TEMPERAMENT_DESCRIPTIONS    # Описания каждого типа
)


class TemperamentTest:
    """Класс теста на темперамент (12 вопросов, 4 типа)"""

    def __init__(self, parent, on_close_callback):
        self.parent = parent
        self.on_close = on_close_callback

        # Настройка окна теста
        self.parent.title("Тест темперамента")
        self.parent.geometry("520x430")
        self.parent.protocol("WM_DELETE_WINDOW", self.on_window_close)

        # Данные теста
        self.questions = TEMPERAMENT_QUESTIONS      # 12 вопросов
        self.current_index = 0                     # Текущий вопрос (0-11)
        self.answers = [None for _ in self.questions]   # Сохранённые ответы

        # Баллы по 4 шкалам: [холерик, сангвиник, флегматик, меланхолик]
        self.scores = [0, 0, 0, 0]

        # Разные варианты сообщений для разнообразия
        self.warning_messages = [
            "Нужно выбрать один из вариантов.",
            "Ответ пока не отмечен.",
            "Выберите подходящий вариант перед продолжением."
        ]

        self.reset_messages = [
            "Очистить текущие ответы?",
            "Начать тест заново?",
            "Сбросить все выбранные варианты?"
        ]

        self.saved_messages = [
            "Результат добавлен в историю.",
            "Сохранение прошло успешно.",
            "Информация записана."
        ]

        self.create_widgets()
        self.show_question()

    def create_widgets(self):
        """Создаёт все элементы интерфейса"""
        # Заголовок
        self.title_label = tk.Label(
            self.parent,
            text="Темперамент",
            font=("Arial", 18, "bold"),
            fg="#d94f45"
        )
        self.title_label.pack(pady=(12, 6))

        # Прогресс (какой вопрос из скольки)
        self.progress_label = tk.Label(
            self.parent,
            text="",
            font=("Arial", 10),
            fg="#757b82"
        )
        self.progress_label.pack()

        # Фрейм для текста вопроса
        self.question_frame = tk.Frame(self.parent)
        self.question_frame.pack(
            fill="x",
            padx=24,
            pady=(20, 12)
        )

        self.question_label = tk.Label(
            self.question_frame,
            text="",
            font=("Arial", 12),
            wraplength=460,
            justify="left"
        )
        self.question_label.pack(anchor="w")

        # Переменная для хранения выбранного ответа (-1 = ничего не выбрано)
        self.answer_var = tk.IntVar(value=-1)

        # Фрейм для радиокнопок (3 варианта ответа)
        self.answer_frame = tk.Frame(self.parent)
        self.answer_frame.pack(
            fill="x",
            padx=40,
            pady=10
        )

        # Варианты ответов: Да (0), Иногда (1), Нет (2)
        answer_options = [
            ("Да", 0),
            ("Иногда", 1),
            ("Нет", 2)
        ]

        self.radio_buttons = []
        for text, value in answer_options:
            radio = tk.Radiobutton(
                self.answer_frame,
                text=text,
                variable=self.answer_var,
                value=value,
                font=("Arial", 11),
                cursor="hand2"
            )
            radio.pack(anchor="w", pady=5)
            self.radio_buttons.append(radio)

        # Фрейм для кнопок навигации
        self.button_frame = tk.Frame(self.parent)
        self.button_frame.pack(pady=25)

        # Кнопка "Назад"
        self.back_button = tk.Button(
            self.button_frame,
            text="← Назад",
            width=13,
            state="disabled",
            command=self.prev_question
        )
        self.back_button.grid(row=0, column=0, padx=5)

        # Кнопка "Дальше" / "Результат"
        self.next_button = tk.Button(
            self.button_frame,
            text="Дальше →",
            width=13,
            bg="#4587e8",
            fg="white",
            activebackground="#3977cf",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.next_question
        )
        self.next_button.grid(row=0, column=1, padx=5)

        # Кнопка сброса
        self.reset_button = tk.Button(
            self.button_frame,
            text="Сброс",
            width=13,
            bg="#d58a2f",
            fg="white",
            activebackground="#bf7824",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.reset_answers
        )
        self.reset_button.grid(row=0, column=2, padx=5)

    def show_question(self):
        """Отображает текущий вопрос и восстанавливает сохранённый ответ"""
        total_questions = len(self.questions)

        # Обновляем прогресс
        self.progress_label.config(
            text=f"Вопрос {self.current_index + 1} из {total_questions}"
        )

        # Показываем текст вопроса (первый элемент кортежа)
        question_text, _ = self.questions[self.current_index]
        self.question_label.config(text=question_text)

        # Восстанавливаем ранее выбранный ответ
        saved_answer = self.answers[self.current_index]
        if saved_answer is None:
            self.answer_var.set(-1)
        else:
            self.answer_var.set(saved_answer)

        # Кнопка "Назад" недоступна на первом вопросе
        if self.current_index == 0:
            self.back_button.config(state="disabled")
        else:
            self.back_button.config(state="normal")

        # На последнем вопросе меняем текст кнопки на "Результат"
        if self.current_index >= total_questions - 1:
            self.next_button.config(text="Результат", bg="#34a853")
        else:
            self.next_button.config(text="Дальше →", bg="#4587e8")

    def next_question(self):
        """Переход к следующему вопросу или завершение теста"""
        answer = self.answer_var.get()

        # Проверка: выбран ли ответ
        if answer == -1:
            messagebox.showwarning(
                "Нет ответа",
                random.choice(self.warning_messages)
            )
            return

        # Обновляем счёт (вычитаем старый ответ, добавляем новый)
        previous_answer = self.answers[self.current_index]
        if previous_answer is not None:
            self.remove_scores(self.current_index, previous_answer)

        self.answers[self.current_index] = answer
        self.update_scores(self.current_index, answer)

        # Если это был последний вопрос — завершаем
        if self.current_index >= len(self.questions) - 1:
            self.finish_test()
            return

        self.current_index += 1
        self.show_question()

    def update_scores(self, question_index, answer):
        """Добавляет баллы за ответ (0=Да:2, 1=Иногда:1, 2=Нет:0)"""
        _, weights = self.questions[question_index]

        # factor: 2 для "Да", 1 для "Иногда", 0 для "Нет"
        if answer == 0:
            factor = 2
        elif answer == 1:
            factor = 1
        else:
            factor = 0

        for i in range(4):
            self.scores[i] += weights[i] * factor

    def remove_scores(self, question_index, answer):
        """Вычитает ранее добавленные баллы (при изменении ответа)"""
        _, weights = self.questions[question_index]

        if answer == 0:
            factor = 2
        elif answer == 1:
            factor = 1
        else:
            factor = 0

        for i in range(4):
            self.scores[i] -= weights[i] * factor

    def prev_question(self):
        """Возврат к предыдущему вопросу"""
        if self.current_index == 0:
            return

        # Сохраняем текущий ответ перед переходом
        current_answer = self.answer_var.get()
        if current_answer != -1:
            self.answers[self.current_index] = current_answer

        self.current_index -= 1
        self.show_question()

    def reset_answers(self):
        """Полный сброс теста (все ответы, баллы, возврат к первому вопросу)"""
        confirm = messagebox.askyesno("Сброс", random.choice(self.reset_messages))
        if not confirm:
            return

        self.answers = [None for _ in self.questions]
        self.scores = [0, 0, 0, 0]
        self.current_index = 0
        self.show_question()

    def finish_test(self):
        """Определяет тип темперамента с максимальным количеством баллов"""
        highest_score = max(self.scores)

        if highest_score == 0:
            result_index = 0
        else:
            result_index = self.scores.index(highest_score)  # Ближайший при равных

        result_name = TEMPERAMENT_NAMES[result_index]
        result_description = TEMPERAMENT_DESCRIPTIONS[result_name]

        self.show_result_window(result_name, result_description)

    def show_result_window(self, result_name, result_description):
        """Отображает окно с результатом и кнопками сохранения / повтора"""
        result_window = tk.Toplevel(self.parent)
        result_window.title("Результат")
        result_window.geometry("520x360")
        result_window.resizable(False, False)

        tk.Label(
            result_window,
            text="Ваш тип темперамента:",
            font=("Arial", 14)
        ).pack(pady=(15, 8))

        tk.Label(
            result_window,
            text=result_name,
            font=("Arial", 20, "bold"),
            fg="#d94f45"
        ).pack()

        tk.Label(
            result_window,
            text=result_description,
            font=("Arial", 11),
            wraplength=470,
            justify="left"
        ).pack(padx=18, pady=14)

        def save_result():
            """Сохраняет результат в файл results.txt"""
            now = datetime.datetime.now()
            formatted_time = now.strftime("%d.%m.%Y %H:%M")

            with open("results.txt", "a", encoding="utf-8") as file:
                file.write(f"[{formatted_time}] Темперамент — {result_name}\n")

            messagebox.showinfo("Сохранение", random.choice(self.saved_messages))

            result_window.destroy()
            self.parent.destroy()
            self.on_close()

        save_button = tk.Button(
            result_window,
            text="Сохранить результат",
            command=save_result,
            bg="#34a853",
            fg="white",
            width=24,
            font=("Arial", 11),
            relief="flat",
            cursor="hand2"
        )
        save_button.pack(pady=(12, 6))

        def restart_test():
            """Перезапуск теста без сохранения"""
            result_window.destroy()
            self.reset_answers()

        retry_button = tk.Button(
            result_window,
            text="Пройти ещё раз",
            command=restart_test,
            bg="#4587e8",
            fg="white",
            width=24,
            font=("Arial", 11),
            relief="flat",
            cursor="hand2"
        )
        retry_button.pack(pady=5)

    def on_window_close(self):
        """Закрытие окна теста с возвратом в главное меню"""
        self.parent.destroy()
        self.on_close()