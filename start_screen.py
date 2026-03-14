import customtkinter as ctk
from PIL import Image
from customtkinter import CTkLabel, set_appearance_mode, CTkImage

class MontyHallApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        # В макетах темный дизайн, поэтому используем dark mode
        set_appearance_mode('dark')
        self.title("Start Screen")
        self.geometry("1440x960")
        self.logo_img = ctk.CTkImage(Image.open("logo.png"), size=(55, 55))
        self.logo_label = ctk.CTkLabel(self, image=self.logo_img, text="")
        self.logo_label.pack(anchor="nw", padx=20, pady=(20, 0))

        # Большие отступы сверху (pady), чтобы текст оказался в центре
        self.title_label = ctk.CTkLabel(
            self,
            text="The Monty Hall\nParadox",
            font=("Arial Bold", 96),
            text_color='#ff2a5f'  # Тот самый розово-красный
        )
        self.title_label.pack(pady=(150, 20))

        self.start_btn = ctk.CTkButton(
            self,
            text="Start a game",
            font=("Arial", 16),
            fg_color='transparent',
            text_color='white',
            hover_color='#1e1e1e'

        )
        self.start_btn.pack(pady=(140, 0))

if __name__ == "__main__":
    app = MontyHallApp()
    app.mainloop()