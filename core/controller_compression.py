import os
import threading
from .interfaces import ICompressor

class CompressionController:
    def __init__(self, engine: ICompressor):
        self.engine = engine

    def get_output_path(self, input_paths, operation_mode: str) -> str:
        """Define a regra de nomeação do arquivo e normaliza o caminho."""
        if operation_mode == "Compactar":
            # input_paths é uma string (caminho único)
            dir_name = os.path.dirname(input_paths)
            base_name = os.path.basename(input_paths).replace(".pdf", "")
            output_path = os.path.join(dir_name, f"{base_name}_compactado.pdf")
        else:
            # input_paths é uma lista de caminhos
            dir_name = os.path.dirname(input_paths[0])
            count = len(input_paths)
            output_path = os.path.join(dir_name, f"{count}_arquivos_compactados.pdf")
        
        return os.path.normpath(output_path)

    def run_compression_task(
            self, input_path, intensity, 
            on_success, on_error,
            **kwargs
    ):
        operation_mode = kwargs.get('operation_mode', "Compactar")
        output_path = self.get_output_path(input_path, operation_mode)

        def compress_task():
            try:
                # Normaliza input_path se for string
                in_p = os.path.normpath(input_path)
                old_size = os.path.getsize(in_p) / 1024
                new_size_bytes = self.engine.compress(
                    in_p, output_path, intensity,
                )
                
                new_size = new_size_bytes / 1024
                reduction = 100 - (new_size / old_size * 100) if old_size > 0 else 0
                
                on_success(reduction, old_size, new_size)
            except Exception as e:
                on_error(str(e))

        def merge_task():
            # Cria um caminho temporário para a união
            temp_merge_path = output_path.replace(".pdf", "_temp_merge.pdf")
            try:
                # 1. Une os arquivos no caminho temporário
                self.engine.merge(
                    input_paths=input_path, output_path=temp_merge_path
                )

                # 2. Compacta do temporário para o destino final
                old_size = os.path.getsize(temp_merge_path) / 1024
                new_size_bytes = self.engine.compress(
                        temp_merge_path, output_path, intensity,
                    )
                
                new_size = new_size_bytes / 1024
                reduction = 100 - (new_size / old_size * 100) if old_size > 0 else 0
                
                on_success(reduction, old_size, new_size)
            except Exception as e:
                on_error(str(e))
            finally:
                # 3. Remove o arquivo temporário
                if os.path.exists(temp_merge_path):
                    try:
                        os.remove(temp_merge_path)
                    except:
                        pass

        if operation_mode == "Compactar":
            threading.Thread(target=compress_task, daemon=True).start()
        else:
            threading.Thread(target=merge_task, daemon=True).start()
