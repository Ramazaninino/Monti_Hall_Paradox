import customtkinter as ctk
from PIL import Image
from customtkinter import CTkLabel, set_appearance_mode

class NewGameWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        # Имитируем темный полупрозрачный фон дашборда
        self.configure(fg_color='#2b2b2b')
        self.title("New Game")
        self.geometry("448x800")


        # Белая карточка модального окна по центру экрана
        self.modal = ctk.CTkFrame(self, fg_color='white', corner_radius=15, width=300)
        self.modal.pack(pady=(50, 0)) # Отступ сверху, чтобы окно было по центру

        # Заголовок
        self.modal_title = ctk.CTkLabel(
            self.modal, text="Start New Game",
            font=("Arial Bold", 22), text_color='black'
        )
        self.modal_title.pack(pady=(40, 5))

        # Подзаголовок
        self.modal_sub = ctk.CTkLabel(
            self.modal, text="Configure your simulation parameters",
            font=("Arial", 14), text_color='gray'
        )
        self.modal_sub.pack(pady=(0, 30))

        # Поле "Количество карт"
        self.qty_label = ctk.CTkLabel(
            self.modal, text="Quantity of Cards:",
            font=("Arial Bold", 14), text_color='black'
        )
        self.qty_label.pack(padx=40, anchor="w")

        self.qty_entry = ctk.CTkEntry(
            self.modal, width=350, height=45, placeholder_text="Write here (3-20)",
            fg_color='#f5f5f5', border_width=0, text_color='black'
        )
        self.qty_entry.pack(pady=(10, 5), padx=40)

        # Текст-подсказка под вводом (как на скриншоте)
        self.hint_label = ctk.CTkLabel(
            self.modal,
            text="Standard game uses 3, but more cards increase the paradox\neffect.",
            font=("Arial", 11), text_color='gray', justify="left"
        )
        self.hint_label.pack(padx=40, anchor="w", pady=(0, 20))

        # Выбор режима игры
        self.mode_label = ctk.CTkLabel(
            self.modal, text="Game Mode:",
            font=("Arial Bold", 14), text_color='black'
        )
        self.mode_label.pack(padx=40, anchor="w")

        # Контейнер для кнопок AUTO и SELF
        self.mode_frame = ctk.CTkFrame(self.modal, fg_color='transparent')
        self.mode_frame.pack(pady=(10, 30), padx=40)

        self.btn_auto = ctk.CTkButton(
            self.mode_frame, text="AUTO", width=150, height=45, fg_color='white',
            border_width=2, border_color='#ff2a5f', text_color='#ff2a5f',
            font=("Arial Bold", 14)
        )
        self.btn_auto.grid(row=0, column=0, padx=(0, 10))

        self.btn_self = ctk.CTkButton(
            self.mode_frame, text="SELF", width=150, height=45, fg_color='#f5f5f5',
            text_color='gray', hover_color='#e0e0e0', font=("Arial Bold", 14)
        )
        self.btn_self.grid(row=0, column=1, padx=(10, 0))

        # Кнопка "Start Game ->"
        self.btn_start = ctk.CTkButton(
            self.modal, text="Start Game ➔", width=300, height=50,
            fg_color='#ff2a5f', text_color='white', font=("Arial Bold", 16)
        )
        self.btn_start.pack(pady=(10, 5), padx=40)

        # Кнопка "Cancel"
        self.btn_cancel = ctk.CTkButton(
            self.modal, text="Cancel", fg_color='transparent',
            text_color='#ff2a5f', width=300, height=40, font=("Arial", 14)
        )
        self.btn_cancel.pack(pady=(5, 30), padx=40)


if __name__ == "__main__":
    app = NewGameWindow()
    app.mainloop()