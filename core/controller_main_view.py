import os
from tkinter import filedialog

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
    