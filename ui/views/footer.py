import customtkinter as ctk

class FooterView(ctk.CTkFrame):
    def __init__(self, master, version, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        self._VERSION = version
        self._setup_widgets()

    def _setup_widgets(self):
        """Configura o rodapé com informação de versão e Label de status"""
        self.info_label = ctk.CTkLabel(
            self, text="Aguardando arquivo...", 
            text_color="gray"
        )
        self.info_label.pack(pady=10)

        self.version_label = ctk.CTkLabel(
            self, text=f"Versão: {self._VERSION}", 
            text_color="gray", font=("Arial", 10)
        )
        self.version_label.pack(fill='x', side='bottom')
        