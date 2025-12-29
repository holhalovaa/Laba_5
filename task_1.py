import tkinter as tk
from tkinter import messagebox

def show_selection():
    selected_indices = listbox.curselection()
    if selected_indices:
        selected_item = listbox.get(selected_indices[0])
        label_result.config(text=f"Выбрано: {selected_item}")
    else:
        messagebox.showwarning("Внимание", "Ничего не выбрано!")

root = tk.Tk()
root.title("Пример Listbox")
root.geometry("250x300")

listbox = tk.Listbox(root)
items = ["Яблоко", "Банан", "Апельсин", "Груша", "Мандарин"]
for item in items:
    listbox.insert(tk.END, item)
listbox.pack(pady=10)

btn_select = tk.Button(root, text="Показать выбранное", command=show_selection)
btn_select.pack(pady=5)

label_result = tk.Label(root, text="Выбрано: ")
label_result.pack(pady=5)

root.mainloop()