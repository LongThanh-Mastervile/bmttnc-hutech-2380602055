import os
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "../platforms"

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(820, 420)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.lbl_title = QtWidgets.QLabel(self.centralwidget)
        self.lbl_title.setGeometry(QtCore.QRect(230, 10, 380, 35))
        font = QtGui.QFont()
        font.setPointSize(15)
        font.setBold(True)
        self.lbl_title.setFont(font)
        self.lbl_title.setText("DIGITAL SIGNATURE (RSA & ECC)")

        self.lbl_rsa = QtWidgets.QLabel(self.centralwidget)
        self.lbl_rsa.setGeometry(QtCore.QRect(40, 55, 130, 25))
        self.lbl_rsa.setText("<b>RSA SIGNATURE</b>")

        self.btn_rsa_keys = QtWidgets.QPushButton(self.centralwidget)
        self.btn_rsa_keys.setGeometry(QtCore.QRect(250, 55, 130, 28))
        self.btn_rsa_keys.setText("Generate RSA Keys")

        self.lbl_rsa_info = QtWidgets.QLabel(self.centralwidget)
        self.lbl_rsa_info.setGeometry(QtCore.QRect(40, 95, 80, 20))
        self.lbl_rsa_info.setText("Information:")

        self.txt_rsa_info = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_rsa_info.setGeometry(QtCore.QRect(40, 120, 340, 80))

        self.lbl_rsa_sign = QtWidgets.QLabel(self.centralwidget)
        self.lbl_rsa_sign.setGeometry(QtCore.QRect(40, 215, 80, 20))
        self.lbl_rsa_sign.setText("Signature:")

        self.txt_rsa_sign = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_rsa_sign.setGeometry(QtCore.QRect(40, 240, 340, 80))

        self.btn_rsa_sign = QtWidgets.QPushButton(self.centralwidget)
        self.btn_rsa_sign.setGeometry(QtCore.QRect(80, 340, 100, 32))
        self.btn_rsa_sign.setText("Sign (RSA)")

        self.btn_rsa_verify = QtWidgets.QPushButton(self.centralwidget)
        self.btn_rsa_verify.setGeometry(QtCore.QRect(240, 340, 100, 32))
        self.btn_rsa_verify.setText("Verify (RSA)")
        self.lbl_ecc = QtWidgets.QLabel(self.centralwidget)
        self.lbl_ecc.setGeometry(QtCore.QRect(440, 55, 130, 25))
        self.lbl_ecc.setText("<b>ECC SIGNATURE</b>")

        self.btn_ecc_keys = QtWidgets.QPushButton(self.centralwidget)
        self.btn_ecc_keys.setGeometry(QtCore.QRect(650, 55, 130, 28))
        self.btn_ecc_keys.setText("Generate ECC Keys")

        self.lbl_ecc_info = QtWidgets.QLabel(self.centralwidget)
        self.lbl_ecc_info.setGeometry(QtCore.QRect(440, 95, 80, 20))
        self.lbl_ecc_info.setText("Information:")

        self.txt_ecc_info = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_ecc_info.setGeometry(QtCore.QRect(440, 120, 340, 80))

        self.lbl_ecc_sign = QtWidgets.QLabel(self.centralwidget)
        self.lbl_ecc_sign.setGeometry(QtCore.QRect(440, 215, 80, 20))
        self.lbl_ecc_sign.setText("Signature:")

        self.txt_ecc_sign = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_ecc_sign.setGeometry(QtCore.QRect(440, 240, 340, 80))

        self.btn_ecc_sign = QtWidgets.QPushButton(self.centralwidget)
        self.btn_ecc_sign.setGeometry(QtCore.QRect(480, 340, 100, 32))
        self.btn_ecc_sign.setText("Sign (ECC)")

        self.btn_ecc_verify = QtWidgets.QPushButton(self.centralwidget)
        self.btn_ecc_verify.setGeometry(QtCore.QRect(640, 340, 100, 32))
        self.btn_ecc_verify.setText("Verify (ECC)")

        MainWindow.setCentralWidget(self.centralwidget)
        MainWindow.setWindowTitle("Digital Signature - RSA & ECC")
