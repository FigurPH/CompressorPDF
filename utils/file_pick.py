import os
from tkinter import filedialog, messagebox



def file_pick():
    file = filedialog.askopenfilename(filetypes=[
    ("Arquivos PDF", "*.pdf")
    ])

    return file