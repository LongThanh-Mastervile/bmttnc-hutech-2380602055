import os
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "../platforms"

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(520, 420)
        self.centralwidget = QtWidgets.QWidget(MainWindow)

        self.lbl_title = QtWidgets.QLabel(self.centralwidget)
        self.lbl_title.setGeometry(QtCore.QRect(120, 15, 300, 30))
        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.lbl_title.setFont(font)
        self.lbl_title.setText("CLASSIC CIPHER DEMO")

        self.lbl_algo = QtWidgets.QLabel(self.centralwidget)
        self.lbl_algo.setGeometry(QtCore.QRect(30, 65, 80, 25))
        self.lbl_algo.setText("Algorithm:")

        self.cb_algo = QtWidgets.QComboBox(self.centralwidget)
        self.cb_algo.setGeometry(QtCore.QRect(120, 65, 350, 28))
        self.cb_algo.addItems(["Vigenere", "Rail Fence", "Playfair", "Transposition"])

        self.lbl_plain = QtWidgets.QLabel(self.centralwidget)
        self.lbl_plain.setGeometry(QtCore.QRect(30, 110, 80, 20))
        self.lbl_plain.setText("Plain Text:")

        self.txt_plain = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_plain.setGeometry(QtCore.QRect(120, 110, 350, 80))

        self.lbl_key = QtWidgets.QLabel(self.centralwidget)
        self.lbl_key.setGeometry(QtCore.QRect(30, 205, 80, 25))
        self.lbl_key.setText("Key:")

        self.txt_key = QtWidgets.QLineEdit(self.centralwidget)
        self.txt_key.setGeometry(QtCore.QRect(120, 205, 350, 28))

        self.lbl_cipher = QtWidgets.QLabel(self.centralwidget)
        self.lbl_cipher.setGeometry(QtCore.QRect(30, 250, 80, 20))
        self.lbl_cipher.setText("Cipher Text:")

        self.txt_cipher = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_cipher.setGeometry(QtCore.QRect(120, 250, 350, 80))

        self.btn_encrypt = QtWidgets.QPushButton(self.centralwidget)
        self.btn_encrypt.setGeometry(QtCore.QRect(150, 350, 100, 32))
        self.btn_encrypt.setText("Encrypt")

        self.btn_decrypt = QtWidgets.QPushButton(self.centralwidget)
        self.btn_decrypt.setGeometry(QtCore.QRect(310, 350, 100, 32))
        self.btn_decrypt.setText("Decrypt")

        MainWindow.setCentralWidget(self.centralwidget)
