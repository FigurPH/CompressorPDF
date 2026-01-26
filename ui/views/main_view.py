import customtkinter as ctk
from core.controller_main_view import MainViewController
from tkinter import messagebox

class MainView(ctk.CTkFrame):
    def __init__(self, master, footer, controller, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)

        self.footer = footer
        self.CompressionController = controller
        self.ViewController = MainViewController()

        self._setup_widgets()
        self._pack_widgets()
        self._setup_events()

    def _setup_widgets(self):
        """Configura os elementos centrais da tela"""
        
        # Seletor de modo
        self.mode_frame = ctk.CTkFrame(self, fg_color="transparent")

        self.mode_segmented = ctk.CTkSegmentedButton(
            self.mode_frame,
            values=["Compactar", "Unir e Compactar"],
            width=400,
            height=30,
            command=self._on_mode_changed
        )
        self.mode_segmented.set("Compactar")  # Valor padrão
        self.mode_segmented.pack(fill="x", padx=20)

        # Botão de seleção
        self.btn_select = ctk.CTkButton(
            self, text="Selecionar PDF"
        )

        # Slider com Snap
        self.slider_label = ctk.CTkLabel(
            self, text="Intensidade: Forte (Recomendado)"
        )
        self.slider = ctk.CTkSlider(
            self,
            from_=0,
            to=100,
            number_of_steps=4,
            command=self._update_slider_label
        )
        self.slider.set(50)
        
        # Botão de Execução
        self.btn_run = ctk.CTkButton(
            self, text="Reduzir Arquivo",
            state="disabled",
            fg_color="#27ae60"
        )
        
    def _pack_widgets(self):
        self.mode_frame.pack(pady=10, fill="x")
        self.btn_select.pack(pady=10)
        self.slider_label.pack(pady=(20,0))
        self.slider.pack(pady=30)
        self.btn_run.pack(pady=10)

    def _setup_events(self):
        self.btn_select.configure(
            command=self._on_select_click
        )
        self.btn_run.configure(
            command=self._on_run_click
        )
        
    def _on_mode_changed(self, value):
        self.ViewController.on_mode_changed(
            value=value,
            operation_mode = self.mode_segmented.get()
        )

    def _on_select_click(self):
        self.selected_path = self.ViewController.on_select_click_controller(
            operation_mode=self.mode_segmented.get(),
            footer=self.footer,
            btn_run=self.btn_run
        )

    def _update_slider_label(self, value):
        ranges = [
            (0, "Intensidade: Mínima (Alta Qualidade*)"),
            (25, "Intensidade: Leve"),
            (50, "Intensidade: Forte (Recomendado)"),
            (75, "Intensidade: Muito forte"),
            (100, "Intensidade: Extrema (Tamanho Mínimo*)"),
        ]

        for intensidade, texto in ranges:
            if value <= intensidade:
                self.slider_label.configure(text=texto)
                break

    def _on_run_click(self):
        """
        Apenas repassa a ordem para o controller
        """
        self.btn_run.configure(state="disabled")
        self.footer.info_label.configure(text="Processando...")
        
        self.CompressionController.run_compression_task(
            self.selected_path,
            self.slider.get(),
            self._on_success,
            self._on_error,
            operation_mode=self.mode_segmented.get()
        )

    def _on_success(self, reduction, old_size, new_size):
        messagebox.showinfo(
            "Sucesso",
            f"""
            Arquivo reduzido em {reduction:.1f}%\n
            Tamanho Original: {old_size:.1f}\n
            Tamanho Reduzido: {new_size:.1f}"""
        )
        self.footer.info_label.configure(text="Concluído!")
        self.btn_run.configure(state="normal")

    def _on_error(self, error_msg):
        messagebox.showerror("Erro", error_msg)
        self.footer.info_label.configure(text="Falha na operação.")
        self.btn_run.configure(state="normal")
