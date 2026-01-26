import os
import threading
from .interfaces import ICompressor
from tkinter import filedialog
from time import sleep
class CompressionController:
    def __init__(self, engine: ICompressor):
        self.engine = engine

    def get_output_path(self, input_path: str, **kwargs) -> str:
        op = self.op
        if op == 1:
            """Define a regra de nomeação do arquivo: _compactado.pdf"""
            dir_name = os.path.dirname(input_path)
            base_name = os.path.basename(input_path).replace(".pdf", "")
            norm_path = os.path.join(dir_name, f"{base_name}_compactado.pdf")
            return os.path.abspath(norm_path)
        if op == 2:
            """Define a regra de nomeação do arquivo: {numero}_arquivos_compactados.pdf"""
            dir_name = os.path.dirname(input_path[0])
            base_name = len(input_path)
            norm_path = os.path.join(dir_name, f"{base_name}_arquivos_temp.pdf")
            return os.path.abspath(norm_path)


    def run_compression_task(
            self, input_path, intensity, 
            on_success, on_error,
            **kwargs
    ):
        if kwargs.get('operation_mode') == "Compactar":
            self.op = 1
            output_path = self.get_output_path(input_path)
        else:
            self.op = 2
            output_path = self.get_output_path(input_path)


        """Orquestra a execução em thread para não travar a UI"""
        def compress_task():
            try:
                old_size = os.path.getsize(input_path) / 1024
                new_size_bytes = self.engine.compress(
                    input_path, output_path, intensity,
                )
                
                new_size = new_size_bytes / 1024
                reduction = 100 - (new_size / old_size * 100)
                
                # Retorna o resultado para a UI via callback
                on_success(reduction, old_size, new_size)
            except Exception as e:
                on_error(str(e))

        def merge_task():
            try:
                merge = self.engine.merge(
                    input_paths=input_path, output_path=output_path,
                    intensity=intensity
                )
                # Compressão
                self.op = 1
                new_name = self.get_output_path(input_path=merge)
                old_size = os.path.getsize(new_name) / 1024
                new_size_bytes = self.engine.compress(
                        input_path=new_name, 
                        output_path=output_path, 
                        intensity=intensity,
                    )
                
                new_size = new_size_bytes / 1024
                reduction = 100 - (new_size / old_size * 100)
                
                # Retorna o resultado para a UI via callback
                on_success(reduction, old_size, new_size)
            except Exception as e:
                on_error(str(e))
        if self.op == 1: threading.Thread(target=compress_task, daemon=True).start()
        if self.op == 2: threading.Thread(target=merge_task, daemon=True).start()

