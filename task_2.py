import tkinter as tk
from tkinter import filedialog, messagebox

def open_file():
    file_path = filedialog.askopenfilename(
        title="Выберите файл",
        filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
    )
    if file_path:
        label_path.config(text=f"Выбран файл:\n{file_path}")
    else:
        messagebox.showinfo("Информация", "Файл не выбран")

root = tk.Tk()
root.title("Диалог выбора файла")
root.geometry("300x150")

btn_open = tk.Button(root, text="Выбрать файл", command=open_file)
btn_open.pack(pady=20)

label_path = tk.Label(root, text="Файл не выбран", wraplength=350)
label_path.pack()

root.mainloop()