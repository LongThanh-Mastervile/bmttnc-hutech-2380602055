import tkinter as tk
from tkinter import scrolledtext
import socket
import ssl
import threading

class SSLServerUI:
    def __init__(self, root):
        self.root = root
        self.root.title("SSL Chat Server UI")
        self.root.geometry("450x380")

        top_frame = tk.Frame(root)
        top_frame.pack(side=tk.TOP, padx=10, pady=10, fill=tk.X)

        self.btn_start = tk.Button(top_frame, text="Khởi động SSL Server (Port 12345)", bg="#1976d2", fg="white", font=("Arial", 10, "bold"), command=self.start_server)
        self.btn_start.pack(fill=tk.X)

        self.log_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', font=("Consolas", 9))
        self.log_area.pack(padx=10, pady=(0, 10), fill=tk.BOTH, expand=True)

        self.clients = []
        self.server_socket = None

    def log(self, text):
        self.log_area.config(state='normal')
        self.log_area.insert(tk.END, text + "\n")
        self.log_area.see(tk.END)
        self.log_area.config(state='disabled')

    def start_server(self):
        self.btn_start.config(state='disabled', text="Server đang chạy trên localhost:12345...")
        threading.Thread(target=self.run_server, daemon=True).start()

    def run_server(self):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind(('localhost', 12345))
        self.server_socket.listen(5)
        self.log("[Hệ thống] Server đang chờ kết nối SSL...")

        while True:
            try:
                client_socket, client_address = self.server_socket.accept()
                context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
                context.load_cert_chain(certfile="./certificates/server-cert.crt", keyfile="./certificates/server-key.key")
                ssl_socket = context.wrap_socket(client_socket, server_side=True)
                threading.Thread(target=self.handle_client, args=(ssl_socket,), daemon=True).start()
            except Exception as e:
                self.log(f"[Lỗi] {e}")
                break

    def handle_client(self, client_socket):
        addr = client_socket.getpeername()
        self.clients.append(client_socket)
        self.log(f"[Kết nối] Đã kết nối với: {addr}")

        try:
            while True:
                data = client_socket.recv(1024)
                if not data:
                    break
                msg = data.decode('utf-8')
                self.log(f"[{addr[1]}]: {msg}")
                for client in self.clients:
                    if client != client_socket:
                        try:
                            client.send(data)
                        except:
                            self.clients.remove(client)
        except:
            pass
        finally:
            self.log(f"[Ngắt kết nối] {addr}")
            if client_socket in self.clients:
                self.clients.remove(client_socket)
            client_socket.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = SSLServerUI(root)
    root.mainloop()
