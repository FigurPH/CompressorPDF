import os
import threading
from .interfaces import ICompressor
from tkinter import filedialog

class CompressionController:
    def __init__(self, engine: ICompressor):
        self.engine = engine

    def get_output_path(self, input_path: str) -> str:
        """Define a regra de nomeação do arquivo: _comprimido.pdf"""
        dir_name = os.path.dirname(input_path)
        base_name = os.path.basename(input_path).replace(".pdf", "")
        return os.path.join(dir_name, f"{base_name}_comprimido.pdf")

    def run_compression_task(
            self, input_path, intensity, on_success, on_error
    ):
        """Orquestra a execução em thread para não travar a UI"""
        def task():
            try:
                output_path = self.get_output_path(input_path)
                old_size = os.path.getsize(input_path) / 1024
                new_size_bytes = self.engine.compress(
                    input_path, output_path, intensity
                )
                
                new_size = new_size_bytes / 1024
                reduction = 100 - (new_size / old_size * 100)
                
                # Retorna o resultado para a UI via callback
                on_success(reduction, old_size, new_size)
            except Exception as e:
                on_error(str(e))

        threading.Thread(target=task, daemon=True).start()

class MainViewController:
    def __init__(self, footer, btn_run):
        self.footer = footer
        self.btn_run = btn_run

    def on_select_click(self):
        path = filedialog.askopenfilename(
            filetypes=[("PDF", "*.pdf")]
        )

        if path:
            self.selected_path = path
            self.footer.info_label.configure(text=os.path.basename(path))
            self.btn_run.configure(state="normal")
            return path
    