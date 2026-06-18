from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QHeaderView,
    QMessageBox, QFrame, QFormLayout
)
from database.db_connection import DatabaseConnection

class DoctorWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_doctor_id = None
        self.init_ui()
        self.load_data()

    def init_ui(self):
        # Layout: Form (left) + Table View (right)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)

        # ----------------- LEFT PANEL: FORM -----------------
        form_card = QFrame()
        form_card.setObjectName("cardFrame")
        form_card.setFixedWidth(320)
        form_layout = QVBoxLayout(form_card)
        form_layout.setContentsMargins(20, 20, 20, 20)
        form_layout.setSpacing(15)

        form_title = QLabel("Doctor Details")
        form_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #ffffff;")
        form_layout.addWidget(form_title)

        fields_layout = QFormLayout()
        fields_layout.setSpacing(12)
        fields_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Dr. Full Name")
        
        self.specialization_input = QLineEdit()
        self.specialization_input.setPlaceholderText("e.g. Cardiology, Pediatrics")
        
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone Number")
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email Address")

        fields_layout.addRow(QLabel("Name:"), self.name_input)
        fields_layout.addRow(QLabel("Specialty:"), self.specialization_input)
        fields_layout.addRow(QLabel("Phone:"), self.phone_input)
        fields_layout.addRow(QLabel("Email:"), self.email_input)

        form_layout.addLayout(fields_layout)

        # Form Buttons
        self.btn_add = QPushButton("Add Doctor")
        self.btn_add.setObjectName("successBtn")
        self.btn_add.clicked.connect(self.add_doctor)
        form_layout.addWidget(self.btn_add)

        self.btn_update = QPushButton("Update Doctor")
        self.btn_update.setObjectName("secondaryBtn")
        self.btn_update.clicked.connect(self.update_doctor)
        self.btn_update.setEnabled(False)
        form_layout.addWidget(self.btn_update)

        self.btn_clear = QPushButton("Clear Form")
        self.btn_clear.setObjectName("secondaryBtn")
        self.btn_clear.clicked.connect(self.clear_form)
        form_layout.addWidget(self.btn_clear)

        form_layout.addStretch()
        layout.addWidget(form_card)

        # ----------------- RIGHT PANEL: TABLE & SEARCH -----------------
        table_panel = QFrame()
        table_panel.setObjectName("cardFrame")
        table_layout = QVBoxLayout(table_panel)
        table_layout.setContentsMargins(20, 20, 20, 20)
        table_layout.setSpacing(15)

        # Search Bar
        search_layout = QHBoxLayout()
        search_lbl = QLabel("🔍 Search:")
        search_lbl.setStyleSheet("font-weight: bold; color: #ffffff;")
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by Doctor Name or Specialization...")
        self.search_input.textChanged.connect(self.search_data)
        
        search_layout.addWidget(search_lbl)
        search_layout.addWidget(self.search_input)
        table_layout.addLayout(search_layout)

        # QTableWidget
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Specialization", "Phone", "Email"])
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.itemSelectionChanged.connect(self.on_row_selected)
        
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Stretch)
        
        table_layout.addWidget(self.table)

        # Table selection actions
        actions_layout = QHBoxLayout()
        self.btn_delete = QPushButton("Delete Selected Doctor")
        self.btn_delete.setObjectName("dangerBtn")
        self.btn_delete.setEnabled(False)
        self.btn_delete.clicked.connect(self.delete_doctor)
        
        actions_layout.addStretch()
        actions_layout.addWidget(self.btn_delete)
        table_layout.addLayout(actions_layout)

        layout.addWidget(table_panel)
        self.setLayout(layout)

    def load_data(self, search_query=""):
        """
        Fetches doctor records from database.
        """
        try:
            with DatabaseConnection() as cursor:
                if search_query:
                    query = """
                        SELECT * FROM doctors 
                        WHERE doctor_name LIKE %s OR specialization LIKE %s
                        ORDER BY doctor_id DESC
                    """
                    param = f"%{search_query}%"
                    cursor.execute(query, (param, param))
                else:
                    cursor.execute("SELECT * FROM doctors ORDER BY doctor_id DESC")
                    
                records = cursor.fetchall()

            self.table.setRowCount(0)
            for row_idx, row in enumerate(records):
                self.table.insertRow(row_idx)
                self.table.setItem(row_idx, 0, QTableWidgetItem(str(row['doctor_id'])))
                self.table.setItem(row_idx, 1, QTableWidgetItem(row['doctor_name']))
                self.table.setItem(row_idx, 2, QTableWidgetItem(row['specialization']))
                self.table.setItem(row_idx, 3, QTableWidgetItem(row['phone']))
                self.table.setItem(row_idx, 4, QTableWidgetItem(row['email']))
                
            self.clear_selection()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to load doctor records: {e}")

    def search_data(self):
        query = self.search_input.text().strip()
        self.load_data(query)

    def add_doctor(self):
        name = self.name_input.text().strip()
        specialty = self.specialization_input.text().strip()
        phone = self.phone_input.text().strip()
        email = self.email_input.text().strip()

        if not name or not specialty or not phone or not email:
            QMessageBox.warning(self, "Validation Error", "Please fill in all doctor details.")
            return

        # Simple email validation
        if "@" not in email or "." not in email:
            QMessageBox.warning(self, "Validation Error", "Please enter a valid email address.")
            return

        try:
            with DatabaseConnection() as cursor:
                cursor.execute(
                    "INSERT INTO doctors (doctor_name, specialization, phone, email) VALUES (%s, %s, %s, %s)",
                    (name, specialty, phone, email)
                )
            QMessageBox.information(self, "Success", f"Doctor '{name}' added successfully!")
            self.clear_form()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to add doctor: {e}")

    def update_doctor(self):
        if not self.selected_doctor_id:
            return

        name = self.name_input.text().strip()
        specialty = self.specialization_input.text().strip()
        phone = self.phone_input.text().strip()
        email = self.email_input.text().strip()

        if not name or not specialty or not phone or not email:
            QMessageBox.warning(self, "Validation Error", "Fields cannot be left empty.")
            return

        try:
            with DatabaseConnection() as cursor:
                cursor.execute(
                    """
                    UPDATE doctors 
                    SET doctor_name = %s, specialization = %s, phone = %s, email = %s 
                    WHERE doctor_id = %s
                    """,
                    (name, specialty, phone, email, self.selected_doctor_id)
                )
            QMessageBox.information(self, "Success", f"Doctor ID {self.selected_doctor_id} updated successfully!")
            self.clear_form()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to update doctor: {e}")

    def delete_doctor(self):
        if not self.selected_doctor_id:
            return

        name = self.name_input.text()
        confirm = QMessageBox.question(
            self, "Delete Confirmation",
            f"Are you sure you want to permanently delete doctor '{name}' (ID: {self.selected_doctor_id})?\n"
            "This action will cancel all corresponding appointments.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirm == QMessageBox.StandardButton.Yes:
            try:
                with DatabaseConnection() as cursor:
                    cursor.execute("DELETE FROM doctors WHERE doctor_id = %s", (self.selected_doctor_id,))
                QMessageBox.information(self, "Success", f"Doctor '{name}' deleted successfully.")
                self.clear_form()
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Database Error", f"Failed to delete doctor: {e}")

    def on_row_selected(self):
        selected_items = self.table.selectedItems()
        if not selected_items:
            self.clear_selection()
            return

        row = selected_items[0].row()
        
        self.selected_doctor_id = int(self.table.item(row, 0).text())
        self.name_input.setText(self.table.item(row, 1).text())
        self.specialization_input.setText(self.table.item(row, 2).text())
        self.phone_input.setText(self.table.item(row, 3).text())
        self.email_input.setText(self.table.item(row, 4).text())

        # Enable update/delete, disable add
        self.btn_add.setEnabled(False)
        self.btn_update.setEnabled(True)
        self.btn_delete.setEnabled(True)

    def clear_selection(self):
        self.selected_doctor_id = None
        self.btn_add.setEnabled(True)
        self.btn_update.setEnabled(False)
        self.btn_delete.setEnabled(False)

    def clear_form(self):
        self.name_input.clear()
        self.specialization_input.clear()
        self.phone_input.clear()
        self.email_input.clear()
        self.table.clearSelection()
        self.clear_selection()
