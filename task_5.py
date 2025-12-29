import tkinter as tk
from tkinter import Toplevel

def open_new_window():
    new_window = Toplevel(root)
    new_window.title("Второе окно")
    new_window.geometry("300x200")
    
    label = tk.Label(new_window, text="Это второе окно!", font=("Arial", 14))
    label.pack(pady=20)
    
    btn_close = tk.Button(new_window, text="Закрыть", command=new_window.destroy)
    btn_close.pack(pady=10)

root = tk.Tk()
root.title("Главное окно")
root.geometry("400x300")

label_main = tk.Label(root, text="Это главное окно", font=("Arial", 16))
label_main.pack(pady=20)

btn_open = tk.Button(root, text="Открыть второе окно", command=open_new_window)
btn_open.pack(pady=10)

btn_exit = tk.Button(root, text="Выход", command=root.destroy, bg="lightcoral")
btn_exit.pack(pady=10)

root.mainloop()