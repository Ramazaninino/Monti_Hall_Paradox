import customtkinter as ctk
from PIL import Image
from customtkinter import CTkLabel, set_appearance_mode, CTkImage


class DashboardScreen(ctk.CTk):
    def __init__(self):
        super().__init__()
        set_appearance_mode('dark')
        self.configure(fg_color='black')
        self.title("Dashboard")
        self.geometry("1440x1024")

        self.logo_img = ctk.CTkImage(Image.open("logo.png"), size=(55, 55))
        self.logo_label = ctk.CTkLabel(self, image=self.logo_img, text="")
        self.logo_label.pack(anchor="nw", padx=20, pady=(20, 0))

        # --- ЗАГОЛОВОК ---
        self.top_title = ctk.CTkLabel(
            self,
            text="The Monty Hall Paradox",
            font=("Arial Bold", 32),
            text_color='#ff2a5f'
        )
        self.top_title.pack(pady=(60, 50))

        # --- КНОПКА "+" ---
        self.add_btn = ctk.CTkButton(
            self, text="+", font=("Arial", 36), text_color='white',
            fg_color='#ff2a5f', width=70, height=70, corner_radius=35,
            hover_color='#d61f49'
        )
        self.add_btn.pack(side="bottom", anchor="e", padx=60, pady=60)

        # --- КОНТЕЙНЕР ДЛЯ КАРТОЧЕК ---
        self.content_frame = ctk.CTkFrame(self, fg_color='transparent')
        self.content_frame.pack(anchor="w", padx=100)

        # --- КАРТОЧКА СТАТИСТИКИ ---
        self.card_frame = ctk.CTkFrame(
            self.content_frame, fg_color='#0d1117', corner_radius=15,
            border_width=1, border_color='#30363d'
        )
        self.card_frame.pack(anchor="w")

        # ==========================================
        # 1. ВЕРХНИЙ БЛОК (GAMES)
        # ==========================================
        self.box_games = ctk.CTkFrame(self.card_frame, fg_color='white', corner_radius=8)
        self.box_games.pack(pady=(30, 10))

        # Строгая фиксация ширины прямо в заголовке, чтобы кубик был ровным
        self.lbl_games_title = ctk.CTkLabel(
            self.box_games, text="GAMES", font=("Arial Bold", 9),
            text_color='#8b949e', width=80, anchor="w"
        )
        self.lbl_games_title.pack(padx=15, pady=(10, 0))

        self.lbl_games_val = ctk.CTkLabel(self.box_games, text="x1", font=("Arial Bold", 16), text_color='#0b132b')
        self.lbl_games_val.pack(anchor="w", padx=15, pady=(0, 10))

        # ==========================================
        # 2. СРЕДНИЙ БЛОК (CARDS и TYPE)
        # ==========================================
        self.middle_row = ctk.CTkFrame(self.card_frame, fg_color='transparent')
        self.middle_row.pack(pady=(0, 20))

        # Плашка CARDS
        self.box_cards = ctk.CTkFrame(self.middle_row, fg_color='white', corner_radius=8)
        self.box_cards.grid(row=0, column=0, padx=(0, 10))

        self.lbl_cards_title = ctk.CTkLabel(
            self.box_cards, text="CARDS", font=("Arial Bold", 9),
            text_color='#8b949e', width=80, anchor="w"
        )
        self.lbl_cards_title.pack(padx=15, pady=(10, 0))
        self.lbl_cards_val = ctk.CTkLabel(self.box_cards, text="x3", font=("Arial Bold", 16), text_color='#0b132b')
        self.lbl_cards_val.pack(anchor="w", padx=15, pady=(0, 10))

        # Плашка TYPE
        self.box_type = ctk.CTkFrame(self.middle_row, fg_color='white', corner_radius=8)
        self.box_type.grid(row=0, column=1, padx=(10, 0))

        self.lbl_type_title = ctk.CTkLabel(
            self.box_type, text="TYPE", font=("Arial Bold", 9),
            text_color='#8b949e', width=80, anchor="w"
        )
        self.lbl_type_title.pack(padx=15, pady=(10, 0))
        self.lbl_type_val = ctk.CTkLabel(self.box_type, text="Auto", font=("Arial Bold", 16), text_color='#0b132b')
        self.lbl_type_val.pack(anchor="w", padx=15, pady=(0, 10))

        # ==========================================
        # 3. НИЖНИЙ БЛОК (WIN RATE и PROGRESS BAR)
        # ==========================================
        self.win_row = ctk.CTkFrame(self.card_frame, fg_color='transparent')
        self.win_row.pack(anchor="w", padx=30)

        self.lbl_percent = ctk.CTkLabel(self.win_row, text="67%", font=("Arial Bold", 28), text_color='#ff2a5f')
        self.lbl_percent.grid(row=0, column=0)

        self.lbl_win_rate = ctk.CTkLabel(self.win_row, text="Win Rate", font=("Arial Bold", 11), text_color='#8b949e')
        self.lbl_win_rate.grid(row=0, column=1, padx=(8, 0), sticky="s", pady=(0, 6))

        # ИСПРАВЛЕНИЕ: Контейнер для полосы загрузки.
        # Это не даст карточке сжаться и сломать весь дизайн!
        self.prog_container = ctk.CTkFrame(self.card_frame, fg_color='transparent')
        self.prog_container.pack(pady=(10, 30), padx=30, anchor="w")

        # Фоновая полоса (серая)
        self.prog_bg = ctk.CTkFrame(self.prog_container, height=6, width=220, fg_color='#21262d', corner_radius=3)
        self.prog_bg.grid(row=0, column=0, sticky="w")

        # Заполненная полоса (красная) накладывается поверх
        self.prog_fill = ctk.CTkFrame(self.prog_container, height=6, width=147, fg_color='#ff2a5f', corner_radius=3)
        self.prog_fill.grid(row=0, column=0, sticky="w")


if __name__ == "__main__":
    app = DashboardScreen()
    app.mainloop()