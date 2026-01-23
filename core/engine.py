import fitz
import os
from .interfaces import ICompressor

class CompressorEngine(ICompressor):
    def compress(self, input_path, output_path, intensity) -> int:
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
    