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

    def _setup_main_window(self):
        self.title("PDF Toolbox")
        self.geometry("500x420")
        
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

    def _setup_main_controls(self):
        """Configura os controles centrais de compressão."""
        # Título
        ctk.CTkLabel(
            self, text="PDF Toolbox", 
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        # Botão de Seleção
        self.btn_select = ctk.CTkButton(
            self, text="Selecionar PDF", 
            command=self._on_select_click
        )
        self.btn_select.pack(pady=10)

        # Slider com Snap
        self.slider_label = ctk.CTkLabel(
            self, text="Intensidade: Forte (Recomendado)"
        )
        self.slider_label.pack(pady=(20,0))

        self.slider = ctk.CTkSlider(
            self,
            from_=0,
            to=100,
            number_of_steps=4,
            command=self._update_slider_label
        )
        self.slider.set(50)
        self.slider.pack(pady=30)

        # Botão de Execução
        self.btn_run = ctk.CTkButton(
            self, text="Reduzir Arquivo", 
            command=self._on_run_click, 
            state="disabled", fg_color="#27ae60"
        )
        self.btn_run.pack(pady=10)
    
    def _update_slider_label(self, value):
        if value <= 0: text = "Intensidade: Mínima (Alta Qualidade)"
        elif value <= 25: text = "Intensidade: Leve"
        elif value <= 50: text = "Intensidade: Forte (Recomendado)"
        elif value <= 75: text = "Intensidade: Muito Forte"
        else: text = "Intensidade: Extrema (Mínimo Tamanho)"
        self.slider_label.configure(text=text)

    def _toggle_label_hover(self, is_hovering: bool):
        """Gerencia o efeito visual do hover (Responsabilidade Única)."""
        color = "#1e90ff" if is_hovering else "gray"
        self.about_label.configure(text_color=color)

    def _on_select_click(self):
        path = filedialog.askopenfilename(filetypes=[("PDF", "*.pdf")])
        if path:
            self.selected_path = path
            self.info_label.configure(text=os.path.basename(path))
            self.btn_run.configure(state="normal")

    def _on_run_click(self):
        """Apenas repassa a ordem para o controller"""
        self.btn_run.configure(state="disabled")
        self.info_label.configure(text="Processando...")
        
        self.controller.run_compression_task(
            input_path=self.selected_path,
            intensity=self.slider.get(),
            on_success=self._handle_success,
            on_error=self._handle_error
        )

    def _handle_success(self, reduction, old_size, new_size):
        messagebox.showinfo(
            "Sucesso",
            f"""
            Arquivo reduzido em {reduction:.1f}%\n
            Tamanho Original: {old_size:.1f}\n
            Tamanho Reduzido: {new_size:.1f}"""
        )
        self.info_label.configure(text="Concluído!")
        self.btn_run.configure(state="normal")

    def _handle_error(self, error_msg):
        messagebox.showerror("Erro", error_msg)
        self.info_label.configure(text="Falha na operação.")
        self.btn_run.configure(state="normal")