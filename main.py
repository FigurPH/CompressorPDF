from ui.window import CompressorApp
from core.engine import CompressorEngine
from core.controller_compression import CompressionController

if __name__ == "__main__":
    # 1. Cria o motor técnico (Low level)
    engine = CompressorEngine()
    
    # 2. Cria o controlador de regras de negócio (Middle level)
    controller = CompressionController(engine=engine)
    
    # 3. Cria a interface (High level)
    app = CompressorApp(controller=controller)
    
    app.mainloop()