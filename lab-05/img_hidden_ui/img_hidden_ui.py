import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
from PIL import Image
import os

class ImageSteganographyUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Steganography UI (Giấu tin trong ảnh)")
        self.root.geometry("560x420")
        self.selected_image_path = ""

        # Khung chọn ảnh
        file_frame = tk.LabelFrame(root, text="1. Chọn tập tin hình ảnh", font=("Arial", 10, "bold"), padx=10, pady=8)
        file_frame.pack(fill=tk.X, padx=10, pady=(10, 5))

        self.path_entry = tk.Entry(file_frame, font=("Arial", 10), state="readonly")
        self.path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))

        tk.Button(file_frame, text="Chọn ảnh...", command=self.browse_image).pack(side=tk.RIGHT)

        # Khung nhập thông điệp bí mật
        msg_frame = tk.LabelFrame(root, text="2. Nhập thông điệp cần giấu (khi Mã hóa)", font=("Arial", 10, "bold"), padx=10, pady=8)
        msg_frame.pack(fill=tk.X, padx=10, pady=5)

        self.msg_entry = tk.Entry(msg_frame, font=("Arial", 11))
        self.msg_entry.pack(fill=tk.X)

        # Khung nút chức năng
        btn_frame = tk.Frame(root)
        btn_frame.pack(fill=tk.X, padx=10, pady=8)

        tk.Button(btn_frame, text="Giấu tin & Lưu thành 'encoded_image.png'", bg="#1976d2", fg="white", font=("Arial", 10, "bold"), command=self.encode_action).pack(side=tk.LEFT, padx=(0, 10))
        tk.Button(btn_frame, text="Giải mã tin từ ảnh đang chọn", bg="#2e7d32", fg="white", font=("Arial", 10, "bold"), command=self.decode_action).pack(side=tk.LEFT)

        # Khung hiển thị kết quả
        self.result_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Consolas", 10))
        self.result_area.pack(padx=10, pady=(0, 10), fill=tk.BOTH, expand=True)

    def browse_image(self):
        file_path = filedialog.askopenfilename(
            title="Chọn hình ảnh",
            filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp"), ("All Files", "*.*")]
        )
        if file_path:
            self.selected_image_path = file_path
            self.path_entry.config(state="normal")
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, file_path)
            self.path_entry.config(state="readonly")

    def encode_action(self):
        if not self.selected_image_path:
            messagebox.showwarning("Thiếu ảnh", "Vui lòng bấm 'Chọn ảnh...' trước!")
            return
        message = self.msg_entry.get()
        if not message:
            messagebox.showwarning("Thiếu thông điệp", "Vui lòng nhập thông điệp cần giấu vào ảnh!")
            return

        try:
            img = Image.open(self.selected_image_path).convert("RGB")
            width, height = img.size
            binary_message = ''.join(format(ord(char), '08b') for char in message)
            binary_message += '1111111111111110'  # Ký hiệu kết thúc giống code gốc

            if len(binary_message) > width * height * 3:
                messagebox.showerror("Lỗi", "Ảnh quá nhỏ so với độ dài thông điệp!")
                return

            data_index = 0
            for row in range(height):
                for col in range(width):
                    pixel = list(img.getpixel((col, row)))
                    for color_channel in range(3):
                        if data_index < len(binary_message):
                            pixel[color_channel] = int(format(pixel[color_channel], '08b')[:-1] + binary_message[data_index], 2)
                            data_index += 1
                    img.putpixel((col, row), tuple(pixel))
                    if data_index >= len(binary_message):
                        break
                if data_index >= len(binary_message):
                    break

            output_path = os.path.join(os.path.dirname(self.selected_image_path), "encoded_image.png")
            img.save(output_path)

            self.result_area.delete(1.0, tk.END)
            self.result_area.insert(tk.END, f"[Giấu tin thành công!]\nẢnh đầu vào: {self.selected_image_path}\nẢnh đã giấu tin: {output_path}\nThông điệp: {message}")
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))

    def decode_action(self):
        if not self.selected_image_path:
            messagebox.showwarning("Thiếu ảnh", "Vui lòng chọn ảnh cần giải mã trước!")
            return

        try:
            img = Image.open(self.selected_image_path).convert("RGB")
            width, height = img.size
            binary_bits = []
            chars = []
            stop_marker = "1111111111111110"

            for row in range(height):
                for col in range(width):
                    pixel = img.getpixel((col, row))
                    for color_channel in range(3):
                        binary_bits.append(format(pixel[color_channel], '08b')[-1])
                        if len(binary_bits) >= 16 and "".join(binary_bits[-16:]) == stop_marker:
                            # Đã gặp điểm dừng, dịch các byte trước điểm dừng
                            valid_bits = "".join(binary_bits[:-16])
                            for i in range(0, len(valid_bits), 8):
                                if i + 8 <= len(valid_bits):
                                    chars.append(chr(int(valid_bits[i:i+8], 2)))
                            decoded_msg = "".join(chars)
                            self.result_area.delete(1.0, tk.END)
                            self.result_area.insert(tk.END, f"[Giải mã thành công!]\nẢnh: {self.selected_image_path}\nThông điệp ẩn: {decoded_msg}")
                            return

            self.result_area.delete(1.0, tk.END)
            self.result_area.insert(tk.END, f"[Không tìm thấy thông điệp hợp lệ]\nẢnh '{os.path.basename(self.selected_image_path)}' không chứa thông điệp được giấu bằng công cụ này.")
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageSteganographyUI(root)
    root.mainloop()
