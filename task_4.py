import tkinter as tk
from tkinter import messagebox

def save_note():
    note_text = text.get("1.0", tk.END).strip()
    
    if not note_text:
        messagebox.showwarning("Внимание", "Заметка пуста!")
        return
    
    try:
        with open("notes.txt", "a", encoding="utf-8") as file:
            file.write(note_text + "\n" + "-"*30 + "\n")
        messagebox.showinfo("Успех", "Заметка сохранена в файл notes.txt")
        text.delete("1.0", tk.END)
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось сохранить: {e}")

root = tk.Tk()
root.title("Мои заметки")
root.geometry("500x400")

label = tk.Label(root, text="Введите вашу заметку:", font=("Arial", 12))
label.pack(pady=10)

text = tk.Text(root, height=15, width=60, font=("Arial", 10))
text.pack(pady=10)

btn_save = tk.Button(root, text="Сохранить заметку", command=save_note, bg="lightblue")
btn_save.pack(pady=10)

root.mainloop()