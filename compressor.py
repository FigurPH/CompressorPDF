import os
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk
import fitz  # PyMuPDF

try:
    import pyi_splash
except ImportError:
    pyi_splash = None

# Função para localizar recursos dentro do .exe (Portable)
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class CompressorApp(ctk.CTk):
    _VERSION = '1.1'
    def __init__(self):
        super().__init__()
        self.title("Compressor PDF ultra-leve")
        self.geometry("500x420")
        
        # Define o ícone na barra de tarefas (carregando do recurso embutido)
        try:
            self.iconbitmap(resource_path("icon.ico"))
        except:
            pass

        # Texto discreto "Sobre" no canto superior direito — clicável
        try:
            self.about_label = ctk.CTkLabel(self, text="Sobre", text_color="gray", font=("Arial", 10), cursor="hand2")
            # posiciona no canto superior direito com pequeno padding
            self.about_label.place(relx=1.0, x=-10, y=10, anchor="ne")
            # clique chama o método about_this
            self.about_label.bind("<Button-1>", lambda e: self.about_this())
            # efeito visual sutil no hover
            self.about_label.bind("<Enter>", lambda e: self.about_label.configure(text_color="#1e90ff"))
            self.about_label.bind("<Leave>", lambda e: self.about_label.configure(text_color="gray"))
        except Exception:
            # fallback silencioso caso CustomTkinter não suporte alguma operação
            pass

        # Texto de versão não clicável no canto inferior direito
        try:
            self.version_label = ctk.CTkLabel(self, text=f"Versão: {self._VERSION}", text_color="gray", font=("Arial", 10))
            # posiciona no canto inferior direito com pequeno padding
            self.version_label.place(relx=1.0, rely=1.0, x=-10, y=-10, anchor="se")
        except Exception:
            # fallback silencioso
            pass

        self.label = ctk.CTkLabel(self, text="Selecione o arquivo PDF", font=("Arial", 16))
        self.label.pack(pady=20)

        self.btn_select = ctk.CTkButton(self, text="Buscar PDF", command=self.select_file)
        self.btn_select.pack(pady=10)

        self.quality_label = ctk.CTkLabel(self, text="Intensidade: Forte (Recomendado)")
        self.quality_label.pack(pady=(20, 0))
        
        # O PARÂMETRO 'number_of_steps' faz o slider dar o "snap"
        # Com 4 passos, ele terá 5 posições fixas (0, 25, 50, 75, 100)
        self.comp_slider = ctk.CTkSlider(
            self, 
            from_=0, 
            to=100, 
            number_of_steps=4, 
            command=self.update_label
        )
        self.comp_slider.set(50) 
        self.comp_slider.pack(pady=10)

        self.btn_run = ctk.CTkButton(self, text="Reduzir Agora", command=self.start_compression, state="disabled", fg_color="#27ae60")
        self.btn_run.pack(pady=25)

        self.status_label = ctk.CTkLabel(self, text="Aguardando arquivo...", text_color="gray")
        self.status_label.pack(pady=10)
        self.selected_path = ""


        '''Fechar o SplashScreen se houver'''
        if pyi_splash:
            pyi_splash.close()

    '''Atualiza o label indicador do nível de compressão'''
    def update_label(self, value):
        if value <= 0: text = "Intensidade: Mínima (Alta Qualidade)"
        elif value <= 25: text = "Intensidade: Leve"
        elif value <= 50: text = "Intensidade: Forte (Recomendado)"
        elif value <= 75: text = "Intensidade: Muito Forte"
        else: text = "Intensidade: Extrema (Mínimo Tamanho)"
        self.quality_label.configure(text=text)

    def select_file(self):
        file = filedialog.askopenfilename(filetypes=[("Arquivos PDF", "*.pdf")])
        if file:
            self.selected_path = file
            self.label.configure(text=os.path.basename(file))
            self.btn_run.configure(state="normal")

    '''Compressão por Rasterização'''
    def raster_compress(self, input_path, output_path, intensity):
        # Mapeia a intensidade para DPI e Qualidade JPEG
        # Invertemos: se intensity é 100, DPI e Quality devem ser baixos.
        dpi = int(150 - (intensity * 0.8)) 
        quality = int(100 - intensity)     
        if quality < 5: quality = 5 # Garante que não fique ilegível
        
        doc = fitz.open(input_path)
        new_doc = fitz.open()

        for page in doc:
            pix = page.get_pixmap(dpi=dpi)
            img_data = pix.tobytes("jpg", jpg_quality=quality)
            new_page = new_doc.new_page(width=page.rect.width, height=page.rect.height)
            new_page.insert_image(page.rect, stream=img_data)

        new_doc.save(output_path, garbage=4, deflate=True)
        new_doc.close()
        doc.close()

    def run_process(self):
        self.status_label.configure(text="Reduzindo... Aguarde.")
        self.btn_run.configure(state="disabled")
        
        dir_name = os.path.dirname(self.selected_path)
        base_name = os.path.basename(self.selected_path).replace(".pdf", "")
        final_path = os.path.join(dir_name, f"{base_name}_comprimido.pdf")
        
        try:
            old_size = os.path.getsize(self.selected_path) / 1024
            self.raster_compress(self.selected_path, final_path, self.comp_slider.get())
            new_size = os.path.getsize(final_path) / 1024
            economia = 100 - (new_size / old_size * 100)

            msg = f"Sucesso!\n\nOriginal: {old_size:.1f} KB\nNovo: {new_size:.1f} KB\nRedução: {economia:.1f}%"
            self.status_label.configure(text="Concluído!")
            messagebox.showinfo("Resultado", msg)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {str(e)}")
            self.status_label.configure(text="Falha.")
        
        self.btn_run.configure(state="normal")

    def start_compression(self):
        threading.Thread(target=self.run_process, daemon=True).start()

    def about_this(self):
        """Exibe uma caixa de diálogo com informações sobre o aplicativo."""
        try:
            info = (
                "Compressor PDF (ultra-leve)\n"
                f"Versão: {self._VERSION}\n\n"
                "Descrição: Reduz o tamanho de PDFs por rasterização das páginas.\n"
                "Interface: CustomTkinter; Processamento: PyMuPDF (fitz).\n\n"
                "Licença: AGPL-3.0-or-later\n"
                "Considere a licença das dependências ao distribuir um executável.\n"
                "\n\n\n"
                "Desenvolvido por Pedro Figur"
            )
            messagebox.showinfo("Sobre", info)
        except Exception as e:
            # fallback simples
            messagebox.showinfo("Sobre", "Compressor PDF. Erro observado:\n" + str(e))


if __name__ == "__main__":
    app = CompressorApp()
    app.mainloop()