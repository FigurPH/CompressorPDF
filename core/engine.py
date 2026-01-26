import fitz
import os
from time import sleep
from .interfaces import ICompressor

class CompressorEngine(ICompressor):
    def compress(self, input_path, output_path, intensity) -> int:
        input_path = os.path.normpath(input_path)
        output_path = os.path.normpath(output_path)
        # Mapeia a intensidade para DPI e Qualidade JPEG
        # Invertemos: se intensity é 100, DPI e Quality devem ser baixos.
        dpi = int(150 - (intensity * 0.8)) 
        quality = int(100 - intensity)     
        if quality < 5: quality = 5 # Garante que não fique ilegível
        
        doc = fitz.open(input_path)
        new_doc = fitz.open()

        for page in doc:
            pix = page.get_pixmap(dpi=dpi)
            img_data = pix.tobytes('jpg', jpg_quality=quality)
            new_page = new_doc.new_page(
                width=page.rect.width, height=page.rect.height
            )
            new_page.insert_image(page.rect, stream=img_data)

        new_doc.save(output_path, garbage=4, deflate=True)
        new_doc.close()
        doc.close()

        return os.path.getsize(output_path)
    
    def merge(self, input_paths, output_path) -> int:
        input_paths = [os.path.normpath(p) for p in input_paths]
        output_path = os.path.normpath(output_path)
        new_doc = fitz.open()
        n_pages = 0

        for pdf_path in input_paths:
                with fitz.open(pdf_path) as pdf:
                    new_doc.insert_pdf(pdf)
                    n_pages += 1
            
        new_doc.save(output_path)
        new_doc.close()

        self.compress(
             input_path=output_path,
             output_path=old_output_path,
             intensity=intensity
        )

        return output_path
    