import customtkinter as ctk
from PIL import Image
from customtkinter import CTkLabel, set_appearance_mode, CTkImage

class StaticGameDesign(ctk.CTk):
    def __init__(self):
        super().__init__()
        set_appearance_mode('dark')
        self.title("The Monty Hall Paradox - Design")
        self.geometry("1440x1024")
        self.logo_img = ctk.CTkImage(Image.open("logo.png"), size=(55, 55))
        self.logo_label = ctk.CTkLabel(self, image=self.logo_img, text="")
        self.logo_label.pack(anchor="nw", padx=20, pady=(20, 0))

        self.main_wrapper = ctk.CTkFrame(self, fg_color='transparent')
        self.main_wrapper.pack(pady=10)

        # ==========================================
        # ЛЕВАЯ КОЛОНКА
        # ==========================================
        self.left_col = ctk.CTkFrame(self.main_wrapper, fg_color='transparent')
        self.left_col.grid(row=0, column=0, sticky="n", padx=(0, 80))

        # 1. БЕЛАЯ КАРТОЧКА: GAME INFO
        self.info_card = ctk.CTkFrame(self.left_col, fg_color='white', corner_radius=15)
        self.info_card.pack(anchor="w",padx=(0,25), pady=(0, 20))

        # ИСПРАВЛЕНИЕ: Задаем ширину 270 прямо в заголовке + anchor="w" прижмет текст влево
        self.info_title = ctk.CTkLabel(
            self.info_card, text="GAME INFO", width=270,
            font=("Arial Bold", 12), text_color="#a0aab5", anchor="w"
        )
        self.info_title.pack(padx=25, pady=(15, 5))

        # Строка: Total Cards
        self.row_total = ctk.CTkFrame(self.info_card, fg_color='transparent')
        self.row_total.pack(anchor="w", padx=25, pady=8)
        self.lbl_total_txt = ctk.CTkLabel(self.row_total, text="Total Cards", font=("Arial", 14), text_color="#a0aab5")
        self.lbl_total_txt.grid(row=0, column=0)
        self.lbl_total_val = ctk.CTkLabel(self.row_total, text="3", font=("Arial Bold", 14), text_color="black")
        self.lbl_total_val.grid(row=0, column=1, padx=(120, 0))

        # Строка: Mode
        self.row_mode = ctk.CTkFrame(self.info_card, fg_color='transparent')
        self.row_mode.pack(anchor="w", padx=25, pady=8)
        self.lbl_mode_txt = ctk.CTkLabel(self.row_mode, text="Mode", font=("Arial", 14), text_color="#a0aab5")
        self.lbl_mode_txt.grid(row=0, column=0)
        self.btn_mode_val = ctk.CTkButton(
            self.row_mode, text="AUTO-PLAY", font=("Arial Bold", 10),
            fg_color="#ff2b5e", text_color="white", width=80, height=24, corner_radius=12
        )
        self.btn_mode_val.grid(row=0, column=1, padx=(70, 0))

        # Строка: Step
        self.row_step = ctk.CTkFrame(self.info_card, fg_color='transparent')
        self.row_step.pack(anchor="w", padx=25, pady=(8, 15))
        self.lbl_step_txt = ctk.CTkLabel(self.row_step, text="Step", font=("Arial", 14), text_color="#a0aab5")
        self.lbl_step_txt.grid(row=0, column=0)
        self.lbl_step_val = ctk.CTkLabel(self.row_step, text="Choose a door", font=("Arial Bold", 14), text_color="black")
        self.lbl_step_val.grid(row=0, column=1, padx=(40, 0))


        # 2. ТЕМНАЯ КАРТОЧКА: ПОДСКАЗКА
        self.tip_card = ctk.CTkFrame(self.left_col, fg_color='#0e1117', corner_radius=15)
        self.tip_card.pack(anchor="w")

        # ИСПРАВЛЕНИЕ: Задаем ширину 270 прямо в заголовке
        self.tip_title = ctk.CTkLabel(
            self.tip_card, text="● CHOOSE ONE DOOR", width=270,
            font=("Arial Bold", 12), text_color="#ff2b5e", anchor="w"
        )
        self.tip_title.pack(padx=25, pady=(15, 10))

        self.tip_desc = ctk.CTkLabel(
            self.tip_card,
            text="There are three doors. Behind one\ndoor is a prize, and behind the\nothers there is nothing. Pick one\ndoor.",
            font=("Arial", 14), text_color="#7b8496", justify="left"
        )
        self.tip_desc.pack(anchor="w", padx=25, pady=(0, 20))


        # ==========================================
        # ПРАВАЯ КОЛОНКА
        # ==========================================
        self.right_col = ctk.CTkFrame(self.main_wrapper, fg_color='transparent')
        self.right_col.grid(row=0, column=1, sticky="n")

        self.game_title = ctk.CTkLabel(
            self.right_col, text="The Monty Hall Paradox",
            font=("Arial Bold", 28), text_color="#ff2b5e"
        )
        self.game_title.pack(pady=(0, 50))

        self.cards_grid = ctk.CTkFrame(self.right_col, fg_color='transparent')
        self.cards_grid.pack()

        self.card_1 = ctk.CTkButton(
            self.cards_grid, text="1", font=("Arial Bold", 28),
            text_color="black", fg_color="white", width=140, height=200, corner_radius=12
        )
        self.card_1.grid(row=0, column=0, padx=15, pady=15)

        self.card_2 = ctk.CTkButton(
            self.cards_grid, text="2", font=("Arial Bold", 28),
            text_color="black", fg_color="white", width=140, height=200, corner_radius=12
        )
        self.card_2.grid(row=0, column=1, padx=15, pady=15)

        self.card_3 = ctk.CTkButton(
            self.cards_grid, text="3", font=("Arial Bold", 28),
            text_color="black", fg_color="white", width=140, height=200, corner_radius=12
        )
        self.card_3.grid(row=0, column=2, padx=15, pady=15)


if __name__ == "__main__":
    app = StaticGameDesign()
    app.mainloop()