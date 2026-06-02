import datetime
import random
import tkinter as tk
from tkinter import messagebox

from tests_data import INTROVERT_QUESTIONS, INTROVERT_RESULTS


class IntrovertTest:
    """Класс теста «Интроверт или Экстраверт»"""

    def __init__(self, parent, on_close_callback):
        self.parent = parent
        self.on_close = on_close_callback

        # Настройка окна теста
        self.parent.title("Тест личности")
        self.parent.geometry("520x420")
        self.parent.protocol("WM_DELETE_WINDOW", self.on_window_close)

        # Данные теста
        self.questions = INTROVERT_QUESTIONS      # Список вопросов (8 шт)
        self.current_index = 0                    # Текущий вопрос
        self.answers = [None for _ in self.questions]  # Сохранённые ответы
        self.score = 0                            # Сумма баллов (0-8)

        # Разные варианты сообщений для разнообразия
        self.warning_messages = [
            "Сначала выберите один из вариантов.",
            "Ответ пока не отмечен.",
            "Нужно выбрать «Да» или «Нет»."
        ]

        self.reset_messages = [
            "Сбросить текущие ответы?",
            "Начать тест заново?",
            "Удалить все выбранные варианты?"
        ]

        self.saved_messages = [
            "Результат добавлен в историю.",
            "Сохранение прошло успешно.",
            "Данные теста записаны."
        ]

        self.create_widgets()
        self.show_question()

    def create_widgets(self):
        """Создаёт все элементы интерфейса"""
        # Заголовок
        self.title_label = tk.Label(
            self.parent,
            text="Интроверт или экстраверт?",
            font=("Arial", 17, "bold"),
            fg="#3c78d8"
        )
        self.title_label.pack(pady=(12, 6))

        # Прогресс (какой вопрос из скольки)
        self.progress_label = tk.Label(
            self.parent,
            text="",
            font=("Arial", 10),
            fg="#6c757d"
        )
        self.progress_label.pack()

        # Фрейм для текста вопроса
        self.question_frame = tk.Frame(self.parent)
        self.question_frame.pack(
            fill="x",
            padx=25,
            pady=(20, 10)
        )

        self.question_label = tk.Label(
            self.question_frame,
            text="",
            font=("Arial", 12),
            wraplength=450,        # Перенос длинных строк
            justify="left"
        )
        self.question_label.pack(anchor="w")

        # Переменная для хранения выбранного ответа (-1 = ничего не выбрано)
        self.answer_var = tk.IntVar(value=-1)

        # Фрейм для радиокнопок
        self.answer_frame = tk.Frame(self.parent)
        self.answer_frame.pack(
            fill="x",
            padx=40,
            pady=10
        )

        # Да — 1 балл
        self.rb_yes = tk.Radiobutton(
            self.answer_frame,
            text="Да",
            variable=self.answer_var,
            value=1,
            font=("Arial", 11),
            cursor="hand2"
        )
        self.rb_yes.pack(anchor="w", pady=5)

        # Нет — 0 баллов
        self.rb_no = tk.Radiobutton(
            self.answer_frame,
            text="Нет",
            variable=self.answer_var,
            value=0,
            font=("Arial", 11),
            cursor="hand2"
        )
        self.rb_no.pack(anchor="w", pady=5)

        # Фрейм для кнопок навигации
        self.button_frame = tk.Frame(self.parent)
        self.button_frame.pack(pady=25)

        # Кнопка "Назад"
        self.back_button = tk.Button(
            self.button_frame,
            text="← Назад",
            width=13,
            command=self.prev_question,
            state="disabled"       # На первом вопросе недоступна
        )
        self.back_button.grid(row=0, column=0, padx=5)

        # Кнопка "Дальше" / "Показать результат"
        self.next_button = tk.Button(
            self.button_frame,
            text="Дальше →",
            width=13,
            command=self.next_question,
            bg="#3c78d8",
            fg="white",
            activebackground="#346ac0",
            activeforeground="white",
            cursor="hand2"
        )
        self.next_button.grid(row=0, column=1, padx=5)

        # Кнопка сброса
        self.reset_button = tk.Button(
            self.button_frame,
            text="Сброс",
            width=13,
            command=self.reset_answers,
            bg="#d98c28",
            fg="white",
            activebackground="#c67d1f",
            activeforeground="white",
            cursor="hand2"
        )
        self.reset_button.grid(row=0, column=2, padx=5)

    def show_question(self):
        """Отображает текущий вопрос и восстанавливает сохранённый ответ"""
        total = len(self.questions)

        # Обновляем прогресс
        self.progress_label.config(
            text=f"Вопрос {self.current_index + 1} / {total}"
        )

        # Показываем текст вопроса
        self.question_label.config(
            text=self.questions[self.current_index]
        )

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

        # На последнем вопросе меняем текст кнопки
        if self.current_index == total - 1:
            self.next_button.config(
                text="Показать результат",
                bg="#34a853"        # Зелёный цвет для завершения
            )
        else:
            self.next_button.config(
                text="Дальше →",
                bg="#3c78d8"
            )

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

        # Обновляем общий счёт (вычитаем старый ответ, добавляем новый)
        old_answer = self.answers[self.current_index]
        if old_answer is not None:
            self.score -= old_answer

        self.answers[self.current_index] = answer
        self.score += answer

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
        """Полный сброс теста (все ответы, счёт, возврат к первому вопросу)"""
        confirm = messagebox.askyesno(
            "Сброс теста",
            random.choice(self.reset_messages)
        )
        if not confirm:
            return

        self.answers = [None for _ in self.questions]
        self.score = 0
        self.current_index = 0
        self.show_question()

    def finish_test(self):
        """Подсчёт результата по шкале 0-8"""
        if self.score <= 2:
            result_name = "Интроверт"
        elif self.score <= 5:
            result_name = "Амбиверт"
        else:
            result_name = "Экстраверт"

        result_text = INTROVERT_RESULTS[result_name]
        self.show_result_window(result_name, result_text)

    def show_result_window(self, result_name, result_text):
        """Отображает окно с результатом и кнопками сохранения / повтора"""
        result_window = tk.Toplevel(self.parent)
        result_window.title("Результат")
        result_window.geometry("520x360")

        tk.Label(
            result_window,
            text="Ваш тип личности:",
            font=("Arial", 14)
        ).pack(pady=(15, 8))

        tk.Label(
            result_window,
            text=result_name,
            font=("Arial", 20, "bold"),
            fg="#3c78d8"
        ).pack()

        tk.Label(
            result_window,
            text=f"Набрано баллов: {self.score} из 8",
            font=("Arial", 11),
            fg="#6c757d"
        ).pack(pady=(5, 10))

        tk.Label(
            result_window,
            text=result_text,
            wraplength=460,
            justify="left",
            font=("Arial", 11)
        ).pack(padx=18, pady=10)

        def save_result():
            """Сохраняет результат в файл results.txt"""
            now = datetime.datetime.now()
            date_string = now.strftime("%d.%m.%Y %H:%M")

            with open("results.txt", "a", encoding="utf-8") as file:
                file.write(
                    f"[{date_string}] "
                    f"Тест личности — {result_name} "
                    f"({self.score}/8)\n"
                )

            messagebox.showinfo(
                "Сохранение",
                random.choice(self.saved_messages)
            )

            result_window.destroy()
            self.parent.destroy()
            self.on_close()

        save_button = tk.Button(
            result_window,
            text="Сохранить результат",
            command=save_result,
            bg="#34a853",
            fg="white",
            width=22,
            font=("Arial", 11),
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
            bg="#3c78d8",
            fg="white",
            width=22,
            font=("Arial", 11),
            cursor="hand2"
        )
        retry_button.pack(pady=5)

    def on_window_close(self):
        """Закрытие окна теста с возвратом в главное меню"""
        self.parent.destroy()
        self.on_close()