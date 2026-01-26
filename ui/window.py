import os
import sys
import customtkinter as ctk
from tkinter import filedialog, messagebox
from time import sleep
from ui.views.header import HeaderView
from ui.views.footer import FooterView
from ui.views.main_view import MainView
try:
    import pyi_splash
except ImportError:
    pyi_splash = None


class CompressorApp(ctk.CTk):
    def __init__(self, controller, **kwargs):
        super().__init__()
        self.controller = controller
        self._VERSION = "1.3"
        self._setup_main_window()
        self._create_widgets()
        
        # Close splash screen if it exists
        if pyi_splash:
            pyi_splash.close()

    def _setup_main_window(self):
        self.title("PDF Toolbox")
        self.resizable(False, False)
        # Desenhar a janela centralizada (Obrigado, Gemini)
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (500 // 2)
        y = (screen_height // 2) - (420 // 2)
        self.geometry(f"500x420+{x}+{y}")

    def _create_widgets(self):
        """Orquestrador da criação da interface."""
        self.header = HeaderView(
            self, version=self._VERSION
        )
        self.header.pack(
            fill='x',
            side='top'
        )
        
        self.footer = FooterView(
            self, version=self._VERSION,
        )
        self.footer.pack(
            fill='x',
            side='bottom'
        )

        self.main_view = MainView(
            self,
            footer=self.footer,
            controller=self.controller
        )
        self.main_view.pack(padx=10)
        self.selected_path = None
