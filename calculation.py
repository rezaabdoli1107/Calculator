import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout, QPushButton, QLineEdit
)

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ماشین حساب")
        self.setGeometry(100, 100, 300, 400)
        self.setStyleSheet("background:black;")
        self.create_ui()

    def create_ui(self):
        self.layout = QVBoxLayout()
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setStyleSheet("font-size: 24px; color:green;")
        self.layout.addWidget(self.display)

        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', 'C', '+',
            '(', ')', '=', 
        ]

        grid = QGridLayout()
        row, col = 0, 0
        for button in buttons:
            btn = QPushButton(button)
            btn.setFixedSize(60, 60)
            btn.setStyleSheet("font-size: 18px; color:red;")
            btn.clicked.connect(self.on_button_click)
            grid.addWidget(btn, row, col)
            col += 1
            if col > 3:
                col = 0
                row += 1

        self.layout.addLayout(grid)
        self.setLayout(self.layout)

    def on_button_click(self):
        btn = self.sender()
        text = btn.text()

        if text == "C":
            self.display.clear()
        elif text == "=":
            try:
                result = eval(self.display.text())
                self.display.setText(str(result))
            except Exception:
                self.display.setText("خطا")
        else:
            self.display.setText(self.display.text() + text)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec_())
