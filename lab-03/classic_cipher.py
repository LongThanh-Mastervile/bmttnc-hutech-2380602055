import sys
import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.classic_cipher import Ui_MainWindow

class ClassicCipherApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def call_api_encrypt(self):
        url = "http://localhost:5000/api/classic/encrypt"
        payload = {
            "algorithm": self.ui.cb_algo.currentText(),
            "plain_text": self.ui.txt_plain.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                self.ui.txt_cipher.setText(response.json()["encrypted_message"])
                QMessageBox.information(self, "Success", "Encrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", "Error while calling API")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Connection Error: {e}")

    def call_api_decrypt(self):
        url = "http://localhost:5000/api/classic/decrypt"
        payload = {
            "algorithm": self.ui.cb_algo.currentText(),
            "cipher_text": self.ui.txt_cipher.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                self.ui.txt_plain.setText(response.json()["decrypted_message"])
                QMessageBox.information(self, "Success", "Decrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", "Error while calling API")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Connection Error: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ClassicCipherApp()
    window.show()
    sys.exit(app.exec_())
