import customtkinter as ctk
from tkinter import messagebox

class HeaderView(ctk.CTkFrame):
    def __init__(self, master, version, **kwargs):
        # Criamos o frame transparente para não interferir no design do fundo
        super().__init__(master, fg_color="transparent", **kwargs)
        
        self.version = version
        self._setup_widgets()

    def _setup_widgets(self):
        """Configura o label 'Sobre' dentro deste frame."""
        self.about_label = ctk.CTkLabel(
            self, text="Sobre", text_color="gray", 
            font=("Arial", 10), cursor="hand2"
        )
        # Usamos pack ou grid dentro do próprio frame do componente
        self.about_label.pack(side="right", padx=10, pady=10)
        
        # Binds
        self.about_label.bind("<Button-1>", lambda e: self._show_about_dialog())
        self.about_label.bind("<Enter>", lambda e: self._set_hover(True))
        self.about_label.bind("<Leave>", lambda e: self._set_hover(False))

    def _set_hover(self, is_hovering: bool):
        color = "#1e90ff" if is_hovering else "gray"
        self.about_label.configure(text_color=color)

    def _show_about_dialog(self):
        try:
            info = (
                "Compressor PDF (ultra-leve)\n"
                f"Versão: {self.version}\n\n"
                "Descrição: Reduz o tamanho de PDFs por rasterização das páginas.\n"
                "Interface: CustomTkinter; Processamento: PyMuPDF (fitz).\n\n"
                "Licença: AGPL-3.0-or-later\n"
                "Desenvolvido por Pedro Figur\n\n\n\n"
                "*Evite usar as compressões mais extremas mínima e máxima, pois elas podem"
                " comprometer a qualidade do PDF."
            )
            messagebox.showinfo("Sobre", info)
        except Exception as e:
            messagebox.showinfo("Sobre", f"Erro ao exibir informações: {e}")