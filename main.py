import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QFont, QIcon
from login_window import LoginWindow

app = QApplication(sys.argv)
app.setFont(QFont("Times New Roman", 12))
app.setWindowIcon(QIcon("images/Icon.ico"))
app.setStyleSheet("""
QWidget { background: #FFFFFF; font-family: 'Times New Roman'; font-size: 12pt; }
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QDateEdit, QTextEdit, QTableWidget {
    border: 1px solid #999; border-radius: 4px; padding: 4px; background: white;
}
QPushButton { background: #00FA9A; border: 1px solid #222; border-radius: 5px; padding: 7px 12px; }
QPushButton:hover { background: #7FFF00; }
QLabel#Title { background: #7FFF00; font-size: 20pt; font-weight: bold; padding: 8px; }
""")

w = LoginWindow()
w.show()
sys.exit(app.exec())
