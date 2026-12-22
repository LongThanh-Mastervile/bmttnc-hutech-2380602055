import tkinter as tk
from tkinter import scrolledtext, messagebox
import hashlib
import time

class Block:
    def __init__(self, index, previous_hash, timestamp, transactions, proof):
        self.index = index
        self.previous_hash = previous_hash
        self.timestamp = timestamp
        self.transactions = transactions
        self.proof = proof
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        data = str(self.index) + str(self.previous_hash) + str(self.timestamp) + str(self.transactions) + str(self.proof)
        return hashlib.sha256(data.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = []
        self.current_transactions = []
        self.create_block(proof=1, previous_hash='0')

    def create_block(self, proof, previous_hash):
        block = Block(len(self.chain) + 1, previous_hash, time.time(), self.current_transactions, proof)
        self.current_transactions = []
        self.chain.append(block)
        return block

    def get_previous_block(self):
        return self.chain[-1]

    def proof_of_work(self, previous_proof):
        new_proof = 1
        while True:
            hash_operation = hashlib.sha256(str(new_proof**2 - previous_proof**2).encode()).hexdigest()
            if hash_operation[:4] == '0000':
                return new_proof
            new_proof += 1

    def add_transaction(self, sender, receiver, amount):
        self.current_transactions.append({'sender': sender, 'receiver': receiver, 'amount': amount})
        return self.get_previous_block().index + 1

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            prev = self.chain[i - 1]
            curr = self.chain[i]
            if curr.previous_hash != prev.hash:
                return False
            if hashlib.sha256(str(curr.proof**2 - prev.proof**2).encode()).hexdigest()[:4] != '0000':
                return False
        return True

class BlockchainAppUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Blockchain Explorer & Miner UI")
        self.root.geometry("620x480")
        self.bc = Blockchain()

        tx_frame = tk.LabelFrame(root, text="Thêm giao dịch mới", font=("Arial", 10, "bold"), padx=10, pady=8)
        tx_frame.pack(fill=tk.X, padx=10, pady=8)

        tk.Label(tx_frame, text="Người gửi:").grid(row=0, column=0, padx=5)
        self.sender_entry = tk.Entry(tx_frame, width=14)
        self.sender_entry.grid(row=0, column=1, padx=5)
        self.sender_entry.insert(0, "Alice")

        tk.Label(tx_frame, text="Người nhận:").grid(row=0, column=2, padx=5)
        self.receiver_entry = tk.Entry(tx_frame, width=14)
        self.receiver_entry.grid(row=0, column=3, padx=5)
        self.receiver_entry.insert(0, "Bob")

        tk.Label(tx_frame, text="Số tiền:").grid(row=0, column=4, padx=5)
        self.amount_entry = tk.Entry(tx_frame, width=10)
        self.amount_entry.grid(row=0, column=5, padx=5)
        self.amount_entry.insert(0, "10")

        tk.Button(tx_frame, text="Thêm giao dịch", bg="#1976d2", fg="white", command=self.add_tx).grid(row=0, column=6, padx=8)

        btn_frame = tk.Frame(root)
        btn_frame.pack(fill=tk.X, padx=10, pady=(0, 8))

        tk.Button(btn_frame, text="Đào Block mới (Mine)", bg="#2e7d32", fg="white", font=("Arial", 10, "bold"), command=self.mine_block).pack(side=tk.LEFT, padx=(0, 8))
        tk.Button(btn_frame, text="Kiểm tra tính hợp lệ (Validate)", bg="#ed6c02", fg="white", font=("Arial", 10, "bold"), command=self.validate_chain).pack(side=tk.LEFT)

        self.display_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Consolas", 9))
        self.display_area.pack(padx=10, pady=(0, 10), fill=tk.BOTH, expand=True)

        self.refresh_chain()

    def add_tx(self):
        s = self.sender_entry.get().strip()
        r = self.receiver_entry.get().strip()
        a = self.amount_entry.get().strip()
        if not s or not r or not a:
            messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập đầy đủ Người gửi, Người nhận và Số tiền!")
            return
        idx = self.bc.add_transaction(s, r, a)
        messagebox.showinfo("Thành công", f"Giao dịch đã được thêm vào hàng chờ cho Block #{idx}!")

    def mine_block(self):
        prev = self.bc.get_previous_block()
        proof = self.bc.proof_of_work(prev.proof)
        self.bc.add_transaction("Genesis", "Miner", 1)
        self.bc.create_block(proof, prev.hash)
        self.refresh_chain()

    def validate_chain(self):
        valid = self.bc.is_chain_valid()
        messagebox.showinfo("Kiểm tra chuỗi", f"Is Blockchain Valid: {valid}")

    def refresh_chain(self):
        self.display_area.delete(1.0, tk.END)
        for block in self.bc.chain:
            self.display_area.insert(tk.END, f"Block #{block.index}\n")
            self.display_area.insert(tk.END, f"Timestamp    : {block.timestamp}\n")
            self.display_area.insert(tk.END, f"Transactions : {block.transactions}\n")
            self.display_area.insert(tk.END, f"Proof        : {block.proof}\n")
            self.display_area.insert(tk.END, f"Previous Hash: {block.previous_hash}\n")
            self.display_area.insert(tk.END, f"Hash         : {block.hash}\n")
            self.display_area.insert(tk.END, "-" * 65 + "\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = BlockchainAppUI(root)
    root.mainloop()
