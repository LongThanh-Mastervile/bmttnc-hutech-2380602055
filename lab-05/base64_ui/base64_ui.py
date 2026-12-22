import tkinter as tk
from tkinter import scrolledtext, messagebox
import base64
import os

class Base64AppUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Base64 Encrypt / Decrypt UI")
        self.root.geometry("500x360")

        top_frame = tk.Frame(root)
        top_frame.pack(side=tk.TOP, padx=10, pady=10, fill=tk.X)

        tk.Label(top_frame, text="Nhập thông tin cần mã hóa:", font=("Arial", 10, "bold")).pack(anchor="w")
        self.input_entry = tk.Entry(top_frame, font=("Arial", 11))
        self.input_entry.pack(fill=tk.X, pady=(5, 8))

        btn_frame = tk.Frame(top_frame)
        btn_frame.pack(fill=tk.X)

        tk.Button(btn_frame, text="1. Mã hóa & Ghi vào data.txt", bg="#1976d2", fg="white", font=("Arial", 10, "bold"), command=self.encrypt_data).pack(side=tk.LEFT, padx=(0, 8))
        tk.Button(btn_frame, text="2. Đọc data.txt & Giải mã", bg="#2e7d32", fg="white", font=("Arial", 10, "bold"), command=self.decrypt_data).pack(side=tk.LEFT)

        self.result_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Consolas", 10))
        self.result_area.pack(padx=10, pady=(0, 10), fill=tk.BOTH, expand=True)

    def encrypt_data(self):
        input_string = self.input_entry.get()
        if not input_string:
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập thông tin cần mã hóa!")
            return
        encoded_string = base64.b64encode(input_string.encode("utf-8")).decode("utf-8")
        with open("data.txt", "w", encoding="utf-8") as file:
            file.write(encoded_string)
        self.result_area.delete(1.0, tk.END)
        self.result_area.insert(tk.END, f"[Đã mã hóa và ghi vào tệp data.txt]\n\nChuỗi Base64:\n{encoded_string}")

    def decrypt_data(self):
        if not os.path.exists("data.txt"):
            messagebox.showerror("Lỗi", "Chưa tìm thấy tệp data.txt! Hãy bấm Mã hóa trước.")
            return
        try:
            with open("data.txt", "r", encoding="utf-8") as file:
                encoded_string = file.read().strip()
            decoded_string = base64.b64decode(encoded_string).decode("utf-8")
            self.result_area.delete(1.0, tk.END)
            self.result_area.insert(tk.END, f"[Đã đọc từ tệp data.txt]\n\nChuỗi Base64: {encoded_string}\nChuỗi sau khi giải mã: {decoded_string}")
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = Base64AppUI(root)
    root.mainloop()
