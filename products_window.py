from PyQt6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QLineEdit,
    QComboBox, QScrollArea, QFrame, QMessageBox, QGridLayout
)
from PyQt6.QtGui import QPixmap, QIcon
from PyQt6.QtCore import Qt
from db import fetch_all, execute
from product_dialog import ProductDialog
from orders_window import OrdersWindow


class ProductsWindow(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle(f"ООО Обувь — товары ({user['role']})")
        self.setWindowIcon(QIcon("images/Icon.ico"))
        self.resize(1050, 700)
        self.orders_window = None

        title = QLabel("Каталог товаров ООО «Обувь»")
        title.setObjectName("Title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        top = QHBoxLayout()
        logo = QLabel()
        logo.setPixmap(QPixmap("images/Icon.png").scaled(70, 70, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        top.addWidget(logo)
        top.addWidget(title, 1)

        self.search = QLineEdit()
        self.search.setPlaceholderText("Поиск по названию, артикулу, описанию")
        self.search.textChanged.connect(self.load_products)

        self.category = QComboBox()
        self.category.addItem("Все категории", None)
        for row in fetch_all("SELECT id, title FROM categories ORDER BY title"):
            self.category.addItem(row["title"], row["id"])
        self.category.currentIndexChanged.connect(self.load_products)

        self.sort = QComboBox()
        self.sort.addItems(["Без сортировки", "Цена ↑", "Цена ↓", "Скидка ↓", "Остаток ↓"])
        self.sort.currentIndexChanged.connect(self.load_products)

        filter_row = QHBoxLayout()
        filter_row.addWidget(self.search, 2)
        filter_row.addWidget(self.category, 1)
        filter_row.addWidget(self.sort, 1)

        self.btn_add = QPushButton("Добавить товар")
        self.btn_orders = QPushButton("Заказы")
        self.btn_refresh = QPushButton("Обновить")
        self.btn_add.clicked.connect(self.add_product)
        self.btn_orders.clicked.connect(self.open_orders)
        self.btn_refresh.clicked.connect(self.load_products)

        buttons = QHBoxLayout()
        buttons.addWidget(self.btn_refresh)
        buttons.addWidget(self.btn_add)
        buttons.addWidget(self.btn_orders)
        buttons.addStretch()
        buttons.addWidget(QLabel(f"Пользователь: {user['full_name']} / {user['role']}"))

        self.area = QScrollArea()
        self.area.setWidgetResizable(True)
        self.container = QWidget()
        self.grid = QGridLayout(self.container)
        self.area.setWidget(self.container)

        layout = QVBoxLayout(self)
        layout.addLayout(top)
        layout.addLayout(filter_row)
        layout.addLayout(buttons)
        layout.addWidget(self.area)

        self.apply_rights()
        self.load_products()

    def apply_rights(self):
        role = self.user["role"]
        can_filter = role in ("Менеджер", "Администратор")
        can_orders = role in ("Менеджер", "Администратор")
        is_admin = role == "Администратор"
        self.search.setEnabled(can_filter)
        self.category.setEnabled(can_filter)
        self.sort.setEnabled(can_filter)
        self.btn_orders.setVisible(can_orders)
        self.btn_add.setVisible(is_admin)

    def load_products(self):
        while self.grid.count():
            item = self.grid.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()

        sql = """
            SELECT p.*, c.title AS category, s.title AS supplier, m.title AS manufacturer, u.title AS unit_title
            FROM products p
            JOIN categories c ON c.id=p.category_id
            JOIN suppliers s ON s.id=p.supplier_id
            JOIN manufacturers m ON m.id=p.manufacturer_id
            JOIN units u ON u.id=p.unit_id
            WHERE 1=1
        """
        params = []
        if self.search.isEnabled() and self.search.text().strip():
            q = "%" + self.search.text().strip() + "%"
            sql += " AND (p.article LIKE %s OR p.title LIKE %s OR p.description LIKE %s)"
            params += [q, q, q]
        if self.category.isEnabled() and self.category.currentData():
            sql += " AND p.category_id=%s"
            params.append(self.category.currentData())
        if self.sort.currentText() == "Цена ↑":
            sql += " ORDER BY p.price ASC"
        elif self.sort.currentText() == "Цена ↓":
            sql += " ORDER BY p.price DESC"
        elif self.sort.currentText() == "Скидка ↓":
            sql += " ORDER BY p.discount DESC"
        elif self.sort.currentText() == "Остаток ↓":
            sql += " ORDER BY p.stock DESC"
        else:
            sql += " ORDER BY p.id"

        rows = fetch_all(sql, params)
        for i, row in enumerate(rows):
            self.grid.addWidget(self.product_card(row), i // 2, i % 2)

    def product_card(self, p):
        card = QFrame()
        card.setFrameShape(QFrame.Shape.StyledPanel)
        bg = "#2E8B57" if int(p["discount"]) > 15 else "#FFFFFF"
        fg = "#FFFFFF" if int(p["discount"]) > 15 else "#000000"
        card.setStyleSheet(f"QFrame {{ background: {bg}; border: 1px solid #999; border-radius: 8px; }} QLabel {{ background: {bg}; color: {fg}; }}")

        img = QLabel()
        pix = QPixmap(p.get("image_path") or "images/picture.png")
        if pix.isNull():
            pix = QPixmap("images/picture.png")
        img.setPixmap(pix.scaled(150, 115, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        img.setAlignment(Qt.AlignmentFlag.AlignCenter)

        price_with_discount = float(p["price"]) * (100 - int(p["discount"])) / 100
        text = QLabel(
            f"<b>{p['title']}</b><br>"
            f"Артикул: {p['article']}<br>"
            f"Категория: {p['category']}<br>"
            f"Производитель: {p['manufacturer']}<br>"
            f"Поставщик: {p['supplier']}<br>"
            f"Цена: {float(p['price']):.2f} руб. | Скидка: {p['discount']}%<br>"
            f"Цена со скидкой: <b>{price_with_discount:.2f} руб.</b><br>"
            f"Остаток: {p['stock']} {p['unit_title']}<br>"
            f"{p.get('description') or ''}"
        )
        text.setWordWrap(True)

        btn_edit = QPushButton("Редактировать")
        btn_delete = QPushButton("Удалить")
        btn_edit.clicked.connect(lambda: self.edit_product(p["id"]))
        btn_delete.clicked.connect(lambda: self.delete_product(p["id"]))
        btn_edit.setVisible(self.user["role"] == "Администратор")
        btn_delete.setVisible(self.user["role"] == "Администратор")

        right = QVBoxLayout()
        right.addWidget(text)
        right.addStretch()
        right.addWidget(btn_edit)
        right.addWidget(btn_delete)

        layout = QHBoxLayout(card)
        layout.addWidget(img)
        layout.addLayout(right, 1)
        return card

    def add_product(self):
        dlg = ProductDialog(self)
        if dlg.exec():
            self.load_products()

    def edit_product(self, product_id):
        dlg = ProductDialog(self, product_id)
        if dlg.exec():
            self.load_products()

    def delete_product(self, product_id):
        if QMessageBox.question(self, "Удаление", "Удалить товар?") == QMessageBox.StandardButton.Yes:
            try:
                execute("DELETE FROM products WHERE id=%s", (product_id,))
                self.load_products()
            except Exception as e:
                QMessageBox.warning(self, "Ошибка", "Товар нельзя удалить, если он есть в заказе.\n" + str(e))

    def open_orders(self):
        self.orders_window = OrdersWindow(self.user)
        self.orders_window.show()
