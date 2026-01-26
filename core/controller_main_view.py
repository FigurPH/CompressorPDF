import os
from tkinter import filedialog

class MainViewController:
    def __init__(self, **kwargs):
        ...

    def on_select_click_controller(self, **kwargs):
        operation_mode = kwargs.get('operation_mode')
        self.footer = kwargs.get('footer')        
        self.btn_run = kwargs.get('btn_run')

        path = self._single_path() if operation_mode == "Compactar" else self._multi_path()
       
        return path
    
    def _single_path(self):
        path = filedialog.askopenfilename(
            filetypes=[("PDF", "*.pdf")]
        )

        if path:
            self.selected_path = path
            self.footer.info_label.configure(text=os.path.basename(path))
            self.btn_run.configure(state="normal")
            return path
        
    def _multi_path(self):
        paths = filedialog.askopenfilenames(
            filetypes=[("PDF", "*.pdf")]
        )

        if paths:
            self.selected_paths = list(paths)  # Converte para lista
            # Pega apenas os nomes dos arquivos
            file_names = [os.path.basename(path) for path in paths]
            
            # Mostra no label (exemplo: "3 arquivos selecionados")
            if len(file_names) == 1:
                self.footer.info_label.configure(text=file_names[0])
            else:
                self.footer.info_label.configure(text=f"{len(file_names)} arquivos selecionados")
            
            self.btn_run.configure(state="normal")
            return list(paths)
        
    def on_mode_changed(self, **kwargs):
        value = kwargs.get('value') 
        operation_mode = kwargs.get('operation_mode')

        if operation_mode != value: operation_mode = value

