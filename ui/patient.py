from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QHeaderView,
    QMessageBox, QFrame, QFormLayout, QComboBox, QSpinBox, QTextEdit
)
from database.db_connection import DatabaseConnection

class PatientWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_patient_id = None
        self.init_ui()
        self.load_data()

    def init_ui(self):
        # Main layout is horizontal: Form (left) + Table View (right)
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

        form_title = QLabel("Patient Details")
        form_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #ffffff;")
        form_layout.addWidget(form_title)

        # Form fields layout
        fields_layout = QFormLayout()
        fields_layout.setSpacing(12)
        fields_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Full Name")
        
        self.age_input = QSpinBox()
        self.age_input.setRange(0, 150)
        self.age_input.setValue(30)
        
        self.gender_input = QComboBox()
        self.gender_input.addItems(["Male", "Female", "Other"])
        
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone Number")
        
        self.address_input = QTextEdit()
        self.address_input.setPlaceholderText("Residential Address")
        self.address_input.setMaximumHeight(80)

        fields_layout.addRow(QLabel("Name:"), self.name_input)
        fields_layout.addRow(QLabel("Age:"), self.age_input)
        fields_layout.addRow(QLabel("Gender:"), self.gender_input)
        fields_layout.addRow(QLabel("Phone:"), self.phone_input)
        fields_layout.addRow(QLabel("Address:"), self.address_input)

        form_layout.addLayout(fields_layout)

        # Action Buttons for Form
        self.btn_add = QPushButton("Add Patient")
        self.btn_add.setObjectName("successBtn")
        self.btn_add.clicked.connect(self.add_patient)
        form_layout.addWidget(self.btn_add)

        self.btn_update = QPushButton("Update Patient")
        self.btn_update.setObjectName("secondaryBtn")
        self.btn_update.clicked.connect(self.update_patient)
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

        # Search Bar Area
        search_layout = QHBoxLayout()
        search_lbl = QLabel("🔍 Search:")
        search_lbl.setStyleSheet("font-weight: bold; color: #ffffff;")
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by Patient Name or Phone...")
        self.search_input.textChanged.connect(self.search_data)
        
        search_layout.addWidget(search_lbl)
        search_layout.addWidget(self.search_input)
        table_layout.addLayout(search_layout)

        # QTableWidget
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Age", "Gender", "Phone", "Address"])
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.itemSelectionChanged.connect(self.on_row_selected)
        
        # Table Header Styling
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.Stretch)
        
        table_layout.addWidget(self.table)

        # Action Buttons for Table Selection
        actions_layout = QHBoxLayout()
        
        self.btn_delete = QPushButton("Delete Selected Patient")
        self.btn_delete.setObjectName("dangerBtn")
        self.btn_delete.setEnabled(False)
        self.btn_delete.clicked.connect(self.delete_patient)
        
        actions_layout.addStretch()
        actions_layout.addWidget(self.btn_delete)
        table_layout.addLayout(actions_layout)

        layout.addWidget(table_panel)
        self.setLayout(layout)

    def load_data(self, search_query=""):
        """
        Loads patient records from database into QTableWidget.
        """
        try:
            with DatabaseConnection() as cursor:
                if search_query:
                    query = """
                        SELECT * FROM patients 
                        WHERE patient_name LIKE %s OR phone LIKE %s
                        ORDER BY patient_id DESC
                    """
                    param = f"%{search_query}%"
                    cursor.execute(query, (param, param))
                else:
                    cursor.execute("SELECT * FROM patients ORDER BY patient_id DESC")
                    
                records = cursor.fetchall()

            self.table.setRowCount(0)
            for row_idx, row in enumerate(records):
                self.table.insertRow(row_idx)
                self.table.setItem(row_idx, 0, QTableWidgetItem(str(row['patient_id'])))
                self.table.setItem(row_idx, 1, QTableWidgetItem(row['patient_name']))
                self.table.setItem(row_idx, 2, QTableWidgetItem(str(row['age'])))
                self.table.setItem(row_idx, 3, QTableWidgetItem(row['gender']))
                self.table.setItem(row_idx, 4, QTableWidgetItem(row['phone']))
                self.table.setItem(row_idx, 5, QTableWidgetItem(row['address']))
                
            self.clear_selection()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to load patient records: {e}")

    def search_data(self):
        query = self.search_input.text().strip()
        self.load_data(query)

    def add_patient(self):
        name = self.name_input.text().strip()
        age = self.age_input.value()
        gender = self.gender_input.currentText()
        phone = self.phone_input.text().strip()
        address = self.address_input.toPlainText().strip()

        if not name or not phone or not address:
            QMessageBox.warning(self, "Validation Error", "Please fill in all the patient details.")
            return

        try:
            with DatabaseConnection() as cursor:
                cursor.execute(
                    "INSERT INTO patients (patient_name, age, gender, phone, address) VALUES (%s, %s, %s, %s, %s)",
                    (name, age, gender, phone, address)
                )
            QMessageBox.information(self, "Success", f"Patient '{name}' added successfully!")
            self.clear_form()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to add patient: {e}")

    def update_patient(self):
        if not self.selected_patient_id:
            return

        name = self.name_input.text().strip()
        age = self.age_input.value()
        gender = self.gender_input.currentText()
        phone = self.phone_input.text().strip()
        address = self.address_input.toPlainText().strip()

        if not name or not phone or not address:
            QMessageBox.warning(self, "Validation Error", "Fields cannot be left empty.")
            return

        try:
            with DatabaseConnection() as cursor:
                cursor.execute(
                    """
                    UPDATE patients 
                    SET patient_name = %s, age = %s, gender = %s, phone = %s, address = %s 
                    WHERE patient_id = %s
                    """,
                    (name, age, gender, phone, address, self.selected_patient_id)
                )
            QMessageBox.information(self, "Success", f"Patient ID {self.selected_patient_id} updated successfully!")
            self.clear_form()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to update patient: {e}")

    def delete_patient(self):
        if not self.selected_patient_id:
            return

        name = self.name_input.text()
        confirm = QMessageBox.question(
            self, "Delete Confirmation",
            f"Are you sure you want to permanently delete patient '{name}' (ID: {self.selected_patient_id})?\n"
            "This action will also cancel any linked appointments.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirm == QMessageBox.StandardButton.Yes:
            try:
                with DatabaseConnection() as cursor:
                    cursor.execute("DELETE FROM patients WHERE patient_id = %s", (self.selected_patient_id,))
                QMessageBox.information(self, "Success", f"Patient '{name}' deleted successfully.")
                self.clear_form()
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Database Error", f"Failed to delete patient: {e}")

    def on_row_selected(self):
        selected_items = self.table.selectedItems()
        if not selected_items:
            self.clear_selection()
            return

        # QTableWidget has multiple items per row. We fetch the first item in the selected row (ID)
        row = selected_items[0].row()
        
        self.selected_patient_id = int(self.table.item(row, 0).text())
        self.name_input.setText(self.table.item(row, 1).text())
        self.age_input.setValue(int(self.table.item(row, 2).text()))
        self.gender_input.setCurrentText(self.table.item(row, 3).text())
        self.phone_input.setText(self.table.item(row, 4).text())
        self.address_input.setText(self.table.item(row, 5).text())

        # Enable updates and deletes, disable add
        self.btn_add.setEnabled(False)
        self.btn_update.setEnabled(True)
        self.btn_delete.setEnabled(True)

    def clear_selection(self):
        self.selected_patient_id = None
        self.btn_add.setEnabled(True)
        self.btn_update.setEnabled(False)
        self.btn_delete.setEnabled(False)

    def clear_form(self):
        self.name_input.clear()
        self.age_input.setValue(30)
        self.gender_input.setCurrentIndex(0)
        self.phone_input.clear()
        self.address_input.clear()
        self.table.clearSelection()
        self.clear_selection()
