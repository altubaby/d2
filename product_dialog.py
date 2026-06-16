from PyQt6.QtWidgets import (
    QDialog, QFormLayout, QLineEdit, QDoubleSpinBox, QSpinBox,
    QTextEdit, QComboBox, QPushButton, QHBoxLayout, QMessageBox
)
from db import fetch_all, fetch_one, execute


class ProductDialog(QDialog):
    def __init__(self, parent=None, product_id=None):
        super().__init__(parent)
        self.product_id = product_id
        self.setWindowTitle("Товар")
        self.resize(480, 520)

        self.article = QLineEdit()
        self.title = QLineEdit()
        self.unit = self.combo("units")
        self.price = QDoubleSpinBox(); self.price.setMaximum(999999); self.price.setDecimals(2)
        self.supplier = self.combo("suppliers")
        self.manufacturer = self.combo("manufacturers")
        self.category = self.combo("categories")
        self.discount = QSpinBox(); self.discount.setRange(0, 100)
        self.stock = QSpinBox(); self.stock.setRange(0, 100000)
        self.description = QTextEdit()
        self.image = QLineEdit(); self.image.setPlaceholderText("например: images/1.jpg")

        form = QFormLayout(self)
        form.addRow("Артикул", self.article)
        form.addRow("Наименование", self.title)
        form.addRow("Единица", self.unit)
        form.addRow("Цена", self.price)
        form.addRow("Поставщик", self.supplier)
        form.addRow("Производитель", self.manufacturer)
        form.addRow("Категория", self.category)
        form.addRow("Скидка, %", self.discount)
        form.addRow("Количество", self.stock)
        form.addRow("Описание", self.description)
        form.addRow("Путь к фото", self.image)

        btn_save = QPushButton("Сохранить")
        btn_cancel = QPushButton("Отмена")
        btn_save.clicked.connect(self.save)
        btn_cancel.clicked.connect(self.reject)
        row = QHBoxLayout(); row.addWidget(btn_save); row.addWidget(btn_cancel)
        form.addRow(row)

        if product_id:
            self.load_product()

    def combo(self, table):
        cb = QComboBox()
        for row in fetch_all(f"SELECT id, title FROM {table} ORDER BY title"):
            cb.addItem(row["title"], row["id"])
        return cb

    def set_combo(self, cb, value):
        idx = cb.findData(value)
        if idx >= 0:
            cb.setCurrentIndex(idx)

    def load_product(self):
        p = fetch_one("SELECT * FROM products WHERE id=%s", (self.product_id,))
        self.article.setText(p["article"])
        self.title.setText(p["title"])
        self.set_combo(self.unit, p["unit_id"])
        self.price.setValue(float(p["price"]))
        self.set_combo(self.supplier, p["supplier_id"])
        self.set_combo(self.manufacturer, p["manufacturer_id"])
        self.set_combo(self.category, p["category_id"])
        self.discount.setValue(int(p["discount"]))
        self.stock.setValue(int(p["stock"]))
        self.description.setText(p.get("description") or "")
        self.image.setText(p.get("image_path") or "")

    def save(self):
        if not self.article.text().strip() or not self.title.text().strip():
            QMessageBox.warning(self, "Ошибка", "Заполните артикул и наименование")
            return
        params = (
            self.article.text().strip(), self.title.text().strip(), self.unit.currentData(), self.price.value(),
            self.supplier.currentData(), self.manufacturer.currentData(), self.category.currentData(),
            self.discount.value(), self.stock.value(), self.description.toPlainText().strip(), self.image.text().strip()
        )
        try:
            if self.product_id:
                execute("""
                    UPDATE products SET article=%s,title=%s,unit_id=%s,price=%s,supplier_id=%s,
                    manufacturer_id=%s,category_id=%s,discount=%s,stock=%s,description=%s,image_path=%s
                    WHERE id=%s
                """, params + (self.product_id,))
            else:
                execute("""
                    INSERT INTO products(article,title,unit_id,price,supplier_id,manufacturer_id,category_id,discount,stock,description,image_path)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """, params)
            self.accept()
        except Exception as e:
            QMessageBox.warning(self, "Ошибка сохранения", str(e))
