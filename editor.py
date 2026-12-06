"""Text Editor — by Shabd Vyas. Built with Tkinter."""
import tkinter as tk
from tkinter import filedialog

class Editor:
    def __init__(self, root):
        self.root = root
        root.title("Shabd Text Editor")
        self.text = tk.Text(root, font=("Consolas", 12))
        self.text.pack(expand=True, fill="both")
        menu = tk.Menu(root)
        file_menu = tk.Menu(menu, tearoff=0)
        file_menu.add_command(label="Open", command=self.open_file)
        file_menu.add_command(label="Save", command=self.save_file)
        menu.add_cascade(label="File", menu=file_menu)
        root.config(menu=menu)

    def open_file(self):
        path = filedialog.askopenfilename()
        if path:
            self.text.delete("1.0", tk.END)
            self.text.insert("1.0", open(path, encoding="utf-8").read())

    def save_file(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            open(path, "w", encoding="utf-8").write(self.text.get("1.0", tk.END))

if __name__ == "__main__":
    root = tk.Tk()
    Editor(root)
    root.mainloop()
