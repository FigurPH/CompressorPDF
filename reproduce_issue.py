import os
import sys

# Adiciona o diretório atual ao path para importar core
sys.path.append(os.getcwd())

import fitz
from core.engine import CompressorEngine
from core.controller_compression import CompressionController

def create_dummy_pdf(path, text):
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((50, 50), text)
    doc.save(path)
    doc.close()

def reproduce():
    # Setup
    input1 = os.path.abspath("test1.pdf")
    input2 = os.path.abspath("test2.pdf")
    create_dummy_pdf(input1, "PDF 1 content")
    create_dummy_pdf(input2, "PDF 2 content")
    
    engine = CompressorEngine()
    controller = CompressionController(engine)
    
    success_called = False
    error_message = None
    
    def on_success(reduction, old, new):
        nonlocal success_called
        success_called = True
        print(f"Sucesso! Redução: {reduction:.2f}%, Old: {old:.2f}KB, New: {new:.2f}KB")

    def on_error(err):
        nonlocal error_message
        error_message = err
        print(f"Erro: {err}")

    # Simula o fluxo de merge e compactação
    print("Iniciando fluxo de Unir e Compactar...")
    controller.run_compression_task(
        input_path=[input1, input2],
        intensity=50,
        on_success=on_success,
        on_error=on_error,
        operation_mode="Unir e Compactar"
    )
    
    # Como é em thread, vamos esperar um pouco
    import time
    timeout = 10
    start = time.time()
    while not success_called and error_message is None and time.time() - start < timeout:
        time.sleep(0.5)
        
    # Cleanup
    for f in [input1, input2, "2_arquivos_compactados.pdf"]:
        if os.path.exists(f):
            try:
                os.remove(f)
                print(f"Removido: {f}")
            except Exception as e:
                print(f"Falha ao remover {f}: {e}")

    if success_called:
        print("VERIFICAÇÃO CONCLUÍDA COM SUCESSO!")
    else:
        print(f"VERIFICAÇÃO FALHOU: {error_message}")

if __name__ == "__main__":
    reproduce()
