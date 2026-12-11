import sys
import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.sign_verify import Ui_MainWindow

class SignVerifyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btn_rsa_keys.clicked.connect(lambda: self.call_gen_keys("rsa"))
        self.ui.btn_rsa_sign.clicked.connect(lambda: self.call_sign("rsa"))
        self.ui.btn_rsa_verify.clicked.connect(lambda: self.call_verify("rsa"))

        self.ui.btn_ecc_keys.clicked.connect(lambda: self.call_gen_keys("ecc"))
        self.ui.btn_ecc_sign.clicked.connect(lambda: self.call_sign("ecc"))
        self.ui.btn_ecc_verify.clicked.connect(lambda: self.call_verify("ecc"))

    def show_msg(self, text):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText(text)
        msg.exec_()

    def call_gen_keys(self, algo):
        url = f"http://localhost:5000/api/{algo}/generate_keys"
        try:
            res = requests.get(url)
            if res.status_code == 200:
                self.show_msg(f"{algo.upper()}: {res.json()['message']}")
            else:
                self.show_msg("Error while calling API")
        except Exception as e:
            self.show_msg(f"Connection Error: {e}")

    def call_sign(self, algo):
        url = f"http://localhost:5000/api/{algo}/sign"
        info = self.ui.txt_rsa_info.toPlainText() if algo == "rsa" else self.ui.txt_ecc_info.toPlainText()
        try:
            res = requests.post(url, json={"message": info})
            if res.status_code == 200:
                sig = res.json()["signature"]
                if algo == "rsa":
                    self.ui.txt_rsa_sign.setText(sig)
                else:
                    self.ui.txt_ecc_sign.setText(sig)
                self.show_msg(f"{algo.upper()}: Signed Successfully")
            else:
                self.show_msg("Error while calling API")
        except Exception as e:
            self.show_msg(f"Connection Error: {e}")

    def call_verify(self, algo):
        url = f"http://localhost:5000/api/{algo}/verify"
        if algo == "rsa":
            info, sig = self.ui.txt_rsa_info.toPlainText(), self.ui.txt_rsa_sign.toPlainText()
        else:
            info, sig = self.ui.txt_ecc_info.toPlainText(), self.ui.txt_ecc_sign.toPlainText()
        try:
            res = requests.post(url, json={"message": info, "signature": sig})
            if res.status_code == 200:
                status = "Verified Successfully" if res.json()["is_verified"] else "Verified Fail"
                self.show_msg(f"{algo.upper()}: {status}")
            else:
                self.show_msg("Error while calling API")
        except Exception as e:
            self.show_msg(f"Connection Error: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SignVerifyApp()
    window.show()
    sys.exit(app.exec_())
