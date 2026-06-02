import datetime
import random
import tkinter as tk
from tkinter import messagebox

from tests_data import (
    PROF_QUESTIONS,          # Список вопросов (текст + категория)
    PROF_CATEGORIES,         # Названия 5 профессиональных сфер
    PROF_DESCRIPTIONS        # Описания сфер и список профессий
)


class ProfTest:
    """Класс профориентационного теста (15 вопросов, 5 сфер)"""

    def __init__(self, parent, on_close_callback):
        self.parent = parent
        self.on_close = on_close_callback

        # Настройка окна теста
        self.parent.title("Профориентационный тест")
        self.parent.geometry("560x470")
        self.parent.protocol("WM_DELETE_WINDOW", self.on_window_close)

        # Данные теста
        self.questions = PROF_QUESTIONS          # 15 вопросов
        self.current_index = 0                  # Текущий вопрос (0-14)

        self.answers = [None for _ in self.questions]   # Сохранённые ответы
        self.scores = [0] * len(PROF_CATEGORIES)        # Баллы по 5 сферам

        # Разные варианты сообщений для разнообразия
        self.warning_texts = [
            "Нужно выбрать один из вариантов.",
            "Ответ пока не отмечен.",
            "Без ответа нельзя перейти дальше."
        ]

        self.reset_texts = [
            "Очистить все ответы и начать заново?",
            "Сбросить текущий результат?",
            "Удалить выбранные варианты?"
        ]

        self.saved_texts = [
            "Результат сохранён.",
            "Информация добавлена в историю.",
            "Данные теста успешно записаны."
        ]

        self.create_widgets()
        self.show_question()

    def create_widgets(self):
        """Создаёт все элементы интерфейса"""
        # Заголовок
        self.title_label = tk.Label(
            self.parent,
            text="Профориентация",
            font=("Arial", 18, "bold"),
            fg="#37b36b"
        )
        self.title_label.pack(pady=(12, 6))

        # Прогресс (какой вопрос из скольки)
        self.progress_label = tk.Label(
            self.parent,
            text="",
            font=("Arial", 10),
            fg="#7a7f87"
        )
        self.progress_label.pack()

        # Фрейм для текста вопроса
        self.question_frame = tk.Frame(self.parent)
        self.question_frame.pack(
            fill="x",
            padx=24,
            pady=(22, 10)
        )

        self.question_label = tk.Label(
            self.question_frame,
            text="",
            font=("Arial", 12),
            justify="left",
            wraplength=500
        )
        self.question_label.pack(anchor="w")

        # Переменная для хранения выбранного ответа (-1 = ничего не выбрано)
        self.answer_var = tk.IntVar(value=-1)

        # Фрейм для радиокнопок (3 варианта ответа)
        self.answer_frame = tk.Frame(self.parent)
        self.answer_frame.pack(
            fill="x",
            padx=40,
            pady=12
        )

        # Варианты ответов: полностью согласен (2 балла), скорее согласен (1), не согласен (0)
        answer_options = [
            ("Полностью согласен", 2),
            ("Скорее согласен", 1),
            ("Не согласен", 0)
        ]

        self.radio_buttons = []

        for text, value in answer_options:
            button = tk.Radiobutton(
                self.answer_frame,
                text=text,
                variable=self.answer_var,
                value=value,
                font=("Arial", 11),
                cursor="hand2"
            )
            button.pack(anchor="w", pady=5)
            self.radio_buttons.append(button)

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
            bg="#37b36b",
            fg="white",
            activebackground="#2fa15f",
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
            bg="#d98d32",
            fg="white",
            activebackground="#c47d26",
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
            self.next_button.config(text="Результат", bg="#2c9b58")
        else:
            self.next_button.config(text="Дальше →", bg="#37b36b")

    def next_question(self):
        """Переход к следующему вопросу или завершение теста"""
        answer = self.answer_var.get()

        # Проверка: выбран ли ответ
        if answer == -1:
            messagebox.showwarning("Нет ответа", random.choice(self.warning_texts))
            return

        # Обновляем счёт (вычитаем старый ответ, добавляем новый)
        old_answer = self.answers[self.current_index]
        if old_answer is not None:
            _, old_category = self.questions[self.current_index]
            self.scores[old_category] -= old_answer

        self.answers[self.current_index] = answer

        _, category = self.questions[self.current_index]
        self.scores[category] += answer

        # Если это был последний вопрос — завершаем
        if self.current_index >= len(self.questions) - 1:
            self.finish_test()
            return

        self.current_index += 1
        self.show_question()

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
        confirm = messagebox.askyesno("Сброс", random.choice(self.reset_texts))
        if not confirm:
            return

        self.answers = [None for _ in self.questions]
        self.scores = [0] * len(PROF_CATEGORIES)
        self.current_index = 0
        self.show_question()

    def finish_test(self):
        """Определяет сферу с максимальным количеством баллов"""
        max_score = max(self.scores)

        if max_score == 0:
            result_index = 0
        else:
            result_index = self.scores.index(max_score)  # Ближайшая при равных

        result_name = PROF_CATEGORIES[result_index]
        result_description = PROF_DESCRIPTIONS[result_name]

        self.show_result_window(result_name, result_description)

    def show_result_window(self, result_name, result_description):
        """Отображает окно с результатом и кнопками сохранения / повтора"""
        result_window = tk.Toplevel(self.parent)
        result_window.title("Результат теста")
        result_window.geometry("560x420")

        tk.Label(
            result_window,
            text="Подходящее направление:",
            font=("Arial", 14)
        ).pack(pady=(15, 8))

        tk.Label(
            result_window,
            text=result_name,
            font=("Arial", 19, "bold"),
            fg="#37b36b"
        ).pack()

        # Показываем все баллы по каждой сфере
        score_lines = []
        for index, category_name in enumerate(PROF_CATEGORIES):
            score_lines.append(f"{category_name}: {self.scores[index]}")

        tk.Label(
            result_window,
            text="\n".join(score_lines),
            font=("Arial", 10),
            fg="#737980",
            justify="left"
        ).pack(pady=12)

        # Описание сферы и список профессий
        tk.Label(
            result_window,
            text=result_description,
            font=("Arial", 11),
            justify="left",
            wraplength=500
        ).pack(padx=18, pady=10)

        def save_result():
            """Сохраняет результат в файл results.txt"""
            current_time = datetime.datetime.now()
            formatted_time = current_time.strftime("%d.%m.%Y %H:%M")

            with open("results.txt", "a", encoding="utf-8") as file:
                file.write(f"[{formatted_time}] Профориентация — {result_name}\n")

            messagebox.showinfo("Сохранение", random.choice(self.saved_texts))

            result_window.destroy()
            self.parent.destroy()
            self.on_close()

        save_button = tk.Button(
            result_window,
            text="Сохранить результат",
            command=save_result,
            bg="#37b36b",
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

        restart_button = tk.Button(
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
        restart_button.pack(pady=5)

    def on_window_close(self):
        """Закрытие окна теста с возвратом в главное меню"""
        self.parent.destroy()
        self.on_close()