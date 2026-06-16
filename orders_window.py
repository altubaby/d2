from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem, QMessageBox
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt
from db import fetch_all, execute
from order_dialog import OrderDialog


class OrdersWindow(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle("ООО Обувь — заказы")
        self.setWindowIcon(QIcon("images/Icon.ico"))
        self.resize(1050, 600)

        title = QLabel("Список заказов")
        title.setObjectName("Title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.table = QTableWidget()
        self.table.setColumnCount(9)
        self.table.setHorizontalHeaderLabels(["№", "Дата", "Доставка", "Пункт выдачи", "Клиент", "Код", "Статус", "Состав", "Сумма"])
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setColumnWidth(0, 55)
        self.table.setColumnWidth(3, 260)
        self.table.setColumnWidth(4, 210)
        self.table.setColumnWidth(7, 250)
        self.table.setColumnWidth(8, 100)

        btn_refresh = QPushButton("Обновить")
        btn_add = QPushButton("Добавить")
        btn_edit = QPushButton("Редактировать")
        btn_delete = QPushButton("Удалить")
        btn_refresh.clicked.connect(self.load_orders)
        btn_add.clicked.connect(self.add_order)
        btn_edit.clicked.connect(self.edit_order)
        btn_delete.clicked.connect(self.delete_order)

        btn_add.setVisible(user["role"] == "Администратор")
        btn_edit.setVisible(user["role"] == "Администратор")
        btn_delete.setVisible(user["role"] == "Администратор")

        row = QHBoxLayout()
        row.addWidget(btn_refresh); row.addWidget(btn_add); row.addWidget(btn_edit); row.addWidget(btn_delete); row.addStretch()

        layout = QVBoxLayout(self)
        layout.addWidget(title)
        layout.addLayout(row)
        layout.addWidget(self.table)
        self.load_orders()

    def load_orders(self):
        rows = fetch_all("""
            SELECT o.id, o.order_date, o.delivery_date, pp.address, u.full_name AS client,
                   o.receive_code, st.title AS status,
                   GROUP_CONCAT(CONCAT(p.article, ' x', oi.quantity) SEPARATOR ', ') AS items,
                   SUM(oi.quantity * p.price * (100 - p.discount) / 100) AS total
            FROM orders o
            JOIN pickup_points pp ON pp.id=o.pickup_point_id
            LEFT JOIN users u ON u.id=o.client_id
            JOIN order_statuses st ON st.id=o.status_id
            JOIN order_items oi ON oi.order_id=o.id
            JOIN products p ON p.id=oi.product_id
            GROUP BY o.id, o.order_date, o.delivery_date, pp.address, u.full_name, o.receive_code, st.title
            ORDER BY o.id
        """)
        self.table.setRowCount(len(rows))
        for r, x in enumerate(rows):
            vals = [x["id"], x["order_date"], x["delivery_date"], x["address"], x.get("client") or "", x["receive_code"], x["status"], x["items"], f"{float(x['total']):.2f}"]
            for c, v in enumerate(vals):
                self.table.setItem(r, c, QTableWidgetItem(str(v)))

    def selected_id(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите заказ")
            return None
        return int(self.table.item(row, 0).text())

    def add_order(self):
        dlg = OrderDialog(self)
        if dlg.exec():
            self.load_orders()

    def edit_order(self):
        oid = self.selected_id()
        if oid:
            dlg = OrderDialog(self, oid)
            if dlg.exec():
                self.load_orders()

    def delete_order(self):
        oid = self.selected_id()
        if oid and QMessageBox.question(self, "Удаление", "Удалить заказ?") == QMessageBox.StandardButton.Yes:
            execute("DELETE FROM orders WHERE id=%s", (oid,))
            self.load_orders()
