import tkinter as tk
from tkinter import scrolledtext, messagebox
import socket
import ssl
import threading

class SSLClientUI:
    def __init__(self, root):
        self.root = root
        self.root.title("SSL Chat Client UI")
        self.root.geometry("450x400")

        input_frame = tk.Frame(root)
        input_frame.pack(side=tk.BOTTOM, padx=10, pady=10, fill=tk.X)

        self.msg_entry = tk.Entry(input_frame, font=("Arial", 11))
        self.msg_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.msg_entry.bind("<Return>", lambda event: self.send_message())

        tk.Button(input_frame, text="Gửi SSL", width=10, bg="#2e7d32", fg="white", command=self.send_message).pack(side=tk.RIGHT)

        self.chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', font=("Arial", 10))
        self.chat_area.pack(side=tk.TOP, padx=10, pady=(10, 0), fill=tk.BOTH, expand=True)

        self.connect_server()

    def append_chat(self, text):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, text + "\n")
        self.chat_area.see(tk.END)
        self.chat_area.config(state='disabled')

    def connect_server(self):
        try:
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE

            self.ssl_socket = context.wrap_socket(client_socket, server_hostname='localhost')
            self.ssl_socket.connect(('localhost', 12345))
            self.append_chat("[Hệ thống] Đã thiết lập kênh truyền bảo mật SSL!")
            threading.Thread(target=self.receive_data, daemon=True).start()
        except Exception as e:
            messagebox.showerror("Lỗi kết nối", f"Không thể kết nối tới SSL Server:\n{e}")
            self.root.destroy()

    def receive_data(self):
        try:
            while True:
                data = self.ssl_socket.recv(1024)
                if not data:
                    break
                self.append_chat("Nhận: " + data.decode('utf-8'))
        except:
            pass
        finally:
            self.append_chat("[Hệ thống] Kết nối đã đóng.")

    def send_message(self):
        msg = self.msg_entry.get().strip()
        if not msg:
            return
        self.msg_entry.delete(0, tk.END)
        self.append_chat("Bạn: " + msg)
        self.ssl_socket.send(msg.encode('utf-8'))

if __name__ == "__main__":
    root = tk.Tk()
    app = SSLClientUI(root)
    root.mainloop()
