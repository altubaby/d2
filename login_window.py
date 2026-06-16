from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
from PyQt6.QtGui import QPixmap, QIcon
from PyQt6.QtCore import Qt
from db import fetch_one
from products_window import ProductsWindow


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ООО Обувь — авторизация")
        self.setWindowIcon(QIcon("images/Icon.ico"))
        self.resize(430, 360)
        self.next_window = None

        title = QLabel("ООО «Обувь»")
        title.setObjectName("Title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        logo = QLabel()
        pix = QPixmap("images/Icon.png")
        logo.setPixmap(pix.scaled(115, 115, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.login = QLineEdit()
        self.login.setPlaceholderText("Логин")
        self.password = QLineEdit()
        self.password.setPlaceholderText("Пароль")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        btn_login = QPushButton("Войти")
        btn_guest = QPushButton("Войти как гость")
        btn_login.clicked.connect(self.check_login)
        btn_guest.clicked.connect(self.guest_login)

        buttons = QHBoxLayout()
        buttons.addWidget(btn_login)
        buttons.addWidget(btn_guest)

        layout = QVBoxLayout(self)
        layout.addWidget(title)
        layout.addWidget(logo)
        layout.addWidget(QLabel("Введите логин и пароль"))
        layout.addWidget(self.login)
        layout.addWidget(self.password)
        layout.addLayout(buttons)

    def check_login(self):
        user = fetch_one("""
            SELECT u.id, u.full_name, u.login, r.title AS role
            FROM users u
            JOIN roles r ON r.id = u.role_id
            WHERE u.login=%s AND u.password=%s
        """, (self.login.text().strip(), self.password.text().strip()))
        if not user:
            QMessageBox.warning(self, "Ошибка", "Неверный логин или пароль")
            return
        self.open_products(user)

    def guest_login(self):
        self.open_products({"id": None, "full_name": "Гость", "login": "guest", "role": "Гость"})

    def open_products(self, user):
        self.next_window = ProductsWindow(user)
        self.next_window.show()
        self.close()
