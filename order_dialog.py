from PyQt6.QtWidgets import (
    QDialog, QFormLayout, QDateEdit, QComboBox, QLineEdit, QSpinBox,
    QPushButton, QHBoxLayout, QVBoxLayout, QTableWidget, QTableWidgetItem, QMessageBox
)
from PyQt6.QtCore import QDate
from db import fetch_all, fetch_one, execute, get_conn


class OrderDialog(QDialog):
    def __init__(self, parent=None, order_id=None):
        super().__init__(parent)
        self.order_id = order_id
        self.setWindowTitle("Заказ")
        self.resize(760, 560)

        self.order_date = QDateEdit(); self.order_date.setCalendarPopup(True); self.order_date.setDate(QDate.currentDate())
        self.delivery_date = QDateEdit(); self.delivery_date.setCalendarPopup(True); self.delivery_date.setDate(QDate.currentDate())
        self.pickup = self.combo("SELECT id, address AS title FROM pickup_points ORDER BY id")
        self.client = self.combo("SELECT id, full_name AS title FROM users ORDER BY full_name")
        self.code = QLineEdit()
        self.status = self.combo("SELECT id, title FROM order_statuses ORDER BY id")

        form = QFormLayout()
        form.addRow("Дата заказа", self.order_date)
        form.addRow("Дата доставки", self.delivery_date)
        form.addRow("Пункт выдачи", self.pickup)
        form.addRow("Клиент", self.client)
        form.addRow("Код получения", self.code)
        form.addRow("Статус", self.status)

        self.items = QTableWidget(0, 2)
        self.items.setHorizontalHeaderLabels(["Товар", "Количество"])
        self.items.setColumnWidth(0, 520)
        self.products = fetch_all("SELECT id, CONCAT(article, ' — ', title) AS title FROM products ORDER BY article")

        btn_add_item = QPushButton("Добавить строку")
        btn_del_item = QPushButton("Удалить строку")
        btn_add_item.clicked.connect(self.add_item_row)
        btn_del_item.clicked.connect(self.del_item_row)
        item_buttons = QHBoxLayout(); item_buttons.addWidget(btn_add_item); item_buttons.addWidget(btn_del_item); item_buttons.addStretch()

        btn_save = QPushButton("Сохранить")
        btn_cancel = QPushButton("Отмена")
        btn_save.clicked.connect(self.save)
        btn_cancel.clicked.connect(self.reject)
        buttons = QHBoxLayout(); buttons.addWidget(btn_save); buttons.addWidget(btn_cancel)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addLayout(item_buttons)
        layout.addWidget(self.items)
        layout.addLayout(buttons)

        if order_id:
            self.load_order()
        else:
            self.add_item_row()

    def combo(self, sql):
        cb = QComboBox()
        for row in fetch_all(sql):
            cb.addItem(row["title"], row["id"])
        return cb

    def set_combo(self, cb, value):
        i = cb.findData(value)
        if i >= 0:
            cb.setCurrentIndex(i)

    def product_combo(self):
        cb = QComboBox()
        for p in self.products:
            cb.addItem(p["title"], p["id"])
        return cb

    def add_item_row(self, product_id=None, qty=1):
        r = self.items.rowCount()
        self.items.insertRow(r)
        cb = self.product_combo()
        if product_id:
            self.set_combo(cb, product_id)
        sp = QSpinBox(); sp.setRange(1, 10000); sp.setValue(qty)
        self.items.setCellWidget(r, 0, cb)
        self.items.setCellWidget(r, 1, sp)

    def del_item_row(self):
        r = self.items.currentRow()
        if r >= 0:
            self.items.removeRow(r)

    def load_order(self):
        o = fetch_one("SELECT * FROM orders WHERE id=%s", (self.order_id,))
        self.order_date.setDate(QDate.fromString(str(o["order_date"]), "yyyy-MM-dd"))
        self.delivery_date.setDate(QDate.fromString(str(o["delivery_date"]), "yyyy-MM-dd"))
        self.set_combo(self.pickup, o["pickup_point_id"])
        self.set_combo(self.client, o["client_id"])
        self.code.setText(str(o["receive_code"]))
        self.set_combo(self.status, o["status_id"])
        for item in fetch_all("SELECT product_id, quantity FROM order_items WHERE order_id=%s", (self.order_id,)):
            self.add_item_row(item["product_id"], item["quantity"])

    def save(self):
        if self.items.rowCount() == 0:
            QMessageBox.warning(self, "Ошибка", "Добавьте товары в заказ")
            return
        try:
            with get_conn() as conn:
                with conn.cursor() as cur:
                    if self.order_id:
                        cur.execute("""
                            UPDATE orders SET order_date=%s, delivery_date=%s, pickup_point_id=%s,
                            client_id=%s, receive_code=%s, status_id=%s WHERE id=%s
                        """, (self.order_date.date().toString("yyyy-MM-dd"), self.delivery_date.date().toString("yyyy-MM-dd"),
                              self.pickup.currentData(), self.client.currentData(), self.code.text().strip(), self.status.currentData(), self.order_id))
                        cur.execute("DELETE FROM order_items WHERE order_id=%s", (self.order_id,))
                        oid = self.order_id
                    else:
                        cur.execute("SELECT COALESCE(MAX(id),0)+1 AS next_id FROM orders")
                        oid = cur.fetchone()["next_id"]
                        cur.execute("""
                            INSERT INTO orders(id, order_date, delivery_date, pickup_point_id, client_id, receive_code, status_id)
                            VALUES (%s,%s,%s,%s,%s,%s,%s)
                        """, (oid, self.order_date.date().toString("yyyy-MM-dd"), self.delivery_date.date().toString("yyyy-MM-dd"),
                              self.pickup.currentData(), self.client.currentData(), self.code.text().strip(), self.status.currentData()))
                    used = set()
                    for r in range(self.items.rowCount()):
                        product_id = self.items.cellWidget(r, 0).currentData()
                        qty = self.items.cellWidget(r, 1).value()
                        if product_id in used:
                            continue
                        used.add(product_id)
                        cur.execute("INSERT INTO order_items(order_id, product_id, quantity) VALUES (%s,%s,%s)", (oid, product_id, qty))
                conn.commit()
            self.accept()
        except Exception as e:
            QMessageBox.warning(self, "Ошибка сохранения", str(e))
