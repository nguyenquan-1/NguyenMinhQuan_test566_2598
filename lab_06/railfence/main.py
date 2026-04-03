import sys
from PyQt5 import QtWidgets, uic
from rail_fence_cipher import RailFenceCipher  # file chứa class của bạn

class MainApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("railfence.ui", self)

        self.cipher = RailFenceCipher()

        self.btnEncrypt.clicked.connect(self.encrypt)
        self.btnDecrypt.clicked.connect(self.decrypt)

    def encrypt(self):
        text = self.inputText.toPlainText()
        key = int(self.keyInput.text())

        result = self.cipher.rail_fence_encrypt(text, key)
        self.resultText.setPlainText(result)

    def decrypt(self):
        text = self.inputText.toPlainText()
        key = int(self.keyInput.text())

        result = self.cipher.rail_fence_decrypt(text, key)
        self.resultText.setPlainText(result)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec_())