from PyQt6.QtCore import Qt, QDate, QTime
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QHeaderView,
    QMessageBox, QFrame, QFormLayout, QComboBox, QDateEdit, QTimeEdit
)
from database.db_connection import DatabaseConnection

class AppointmentWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_appointment_id = None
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
        form_card.setFixedWidth(340)
        form_layout = QVBoxLayout(form_card)
        form_layout.setContentsMargins(20, 20, 20, 20)
        form_layout.setSpacing(15)

        form_title = QLabel("Book/Edit Appointment")
        form_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #ffffff;")
        form_layout.addWidget(form_title)

        fields_layout = QFormLayout()
        fields_layout.setSpacing(12)
        fields_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)

        # Dropdowns populated from DB
        self.patient_combo = QComboBox()
        self.doctor_combo = QComboBox()

        # Date and Time pickers
        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        
        self.time_input = QTimeEdit()
        self.time_input.setTime(QTime.currentTime())
        
        # Status
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Scheduled", "Completed", "Cancelled"])

        fields_layout.addRow(QLabel("Patient:"), self.patient_combo)
        fields_layout.addRow(QLabel("Doctor:"), self.doctor_combo)
        fields_layout.addRow(QLabel("Date:"), self.date_input)
        fields_layout.addRow(QLabel("Time:"), self.time_input)
        fields_layout.addRow(QLabel("Status:"), self.status_combo)

        form_layout.addLayout(fields_layout)

        # Form Buttons
        self.btn_book = QPushButton("Book Appointment")
        self.btn_book.setObjectName("successBtn")
        self.btn_book.clicked.connect(self.book_appointment)
        form_layout.addWidget(self.btn_book)

        self.btn_cancel_appt = QPushButton("Cancel Appointment")
        self.btn_cancel_appt.setObjectName("dangerBtn")
        self.btn_cancel_appt.clicked.connect(self.cancel_appointment)
        self.btn_cancel_appt.setEnabled(False)
        form_layout.addWidget(self.btn_cancel_appt)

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
        self.search_input.setPlaceholderText("Search by Patient Name or Doctor Name...")
        self.search_input.textChanged.connect(self.search_data)
        
        search_layout.addWidget(search_lbl)
        search_layout.addWidget(self.search_input)
        table_layout.addLayout(search_layout)

        # QTableWidget
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Patient Name", "Doctor Name", "Date", "Time", "Status", "Actions"])
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.itemSelectionChanged.connect(self.on_row_selected)
        
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(6, QHeaderView.ResizeMode.Stretch)
        
        table_layout.addWidget(self.table)

        # Delete Button
        actions_layout = QHBoxLayout()
        self.btn_delete = QPushButton("Delete Appointment Record")
        self.btn_delete.setObjectName("dangerBtn")
        self.btn_delete.setEnabled(False)
        self.btn_delete.clicked.connect(self.delete_appointment)
        
        actions_layout.addStretch()
        actions_layout.addWidget(self.btn_delete)
        table_layout.addLayout(actions_layout)

        layout.addWidget(table_panel)
        self.setLayout(layout)

    def populate_dropdowns(self):
        """
        Loads all patients and doctors from the database into the comboboxes.
        """
        self.patient_combo.clear()
        self.doctor_combo.clear()

        try:
            with DatabaseConnection() as cursor:
                # Fetch Patients
                cursor.execute("SELECT patient_id, patient_name FROM patients ORDER BY patient_name ASC")
                patients = cursor.fetchall()
                for p in patients:
                    # Item display text, item data (internal ID)
                    self.patient_combo.addItem(f"{p['patient_name']} (ID: {p['patient_id']})", p['patient_id'])

                # Fetch Doctors
                cursor.execute("SELECT doctor_id, doctor_name, specialization FROM doctors ORDER BY doctor_name ASC")
                doctors = cursor.fetchall()
                for d in doctors:
                    self.doctor_combo.addItem(f"Dr. {d['doctor_name']} - {d['specialization']} (ID: {d['doctor_id']})", d['doctor_id'])

            if self.patient_combo.count() == 0:
                self.patient_combo.addItem("No Patients Found. Please add a patient.", None)
            if self.doctor_combo.count() == 0:
                self.doctor_combo.addItem("No Doctors Found. Please add a doctor.", None)

        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to populate dropdowns: {e}")

    def load_data(self, search_query=""):
        """
        Queries appointments with JOINs and loads into the table.
        Also triggers dropdown refreshes so dropdowns are always synced.
        """
        self.populate_dropdowns()

        try:
            with DatabaseConnection() as cursor:
                query = """
                    SELECT a.appointment_id, a.patient_id, p.patient_name, 
                           a.doctor_id, d.doctor_name, a.appointment_date, 
                           a.appointment_time, a.status 
                    FROM appointments a
                    JOIN patients p ON a.patient_id = p.patient_id
                    JOIN doctors d ON a.doctor_id = d.doctor_id
                """
                
                if search_query:
                    query += " WHERE p.patient_name LIKE %s OR d.doctor_name LIKE %s"
                    query += " ORDER BY a.appointment_date DESC, a.appointment_time DESC"
                    param = f"%{search_query}%"
                    cursor.execute(query, (param, param))
                else:
                    query += " ORDER BY a.appointment_date DESC, a.appointment_time DESC"
                    cursor.execute(query)
                    
                records = cursor.fetchall()

            self.table.setRowCount(0)
            for row_idx, row in enumerate(records):
                # Format date and time
                date_str = str(row['appointment_date'])
                # Convert time object (or timedelta) to string nicely
                time_str = str(row['appointment_time'])

                self.table.insertRow(row_idx)
                self.table.setItem(row_idx, 0, QTableWidgetItem(str(row['appointment_id'])))
                self.table.setItem(row_idx, 1, QTableWidgetItem(row['patient_name']))
                self.table.setItem(row_idx, 2, QTableWidgetItem(f"Dr. {row['doctor_name']}"))
                self.table.setItem(row_idx, 3, QTableWidgetItem(date_str))
                self.table.setItem(row_idx, 4, QTableWidgetItem(time_str))
                self.table.setItem(row_idx, 5, QTableWidgetItem(row['status']))
                
                # Make status stand out visually
                status_item = self.table.item(row_idx, 5)
                if row['status'] == "Scheduled":
                    status_item.setForeground(Qt.GlobalColor.cyan)
                elif row['status'] == "Completed":
                    status_item.setForeground(Qt.GlobalColor.green)
                else:
                    status_item.setForeground(Qt.GlobalColor.red)
                
                # Extra details
                self.table.setItem(row_idx, 6, QTableWidgetItem(f"P-ID: {row['patient_id']} / D-ID: {row['doctor_id']}"))

            self.clear_selection()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to load appointments: {e}")

    def search_data(self):
        query = self.search_input.text().strip()
        self.load_data(query)

    def book_appointment(self):
        patient_id = self.patient_combo.currentData()
        doctor_id = self.doctor_combo.currentData()
        appt_date = self.date_input.date().toString("yyyy-MM-dd")
        appt_time = self.time_input.time().toString("HH:mm:ss")
        status = self.status_combo.currentText()

        if not patient_id or not doctor_id:
            QMessageBox.warning(self, "Validation Error", "Please ensure a patient and doctor are selected.")
            return

        try:
            with DatabaseConnection() as cursor:
                if self.selected_appointment_id:
                    # Update Existing Appointment
                    cursor.execute(
                        """
                        UPDATE appointments 
                        SET patient_id = %s, doctor_id = %s, appointment_date = %s, appointment_time = %s, status = %s 
                        WHERE appointment_id = %s
                        """,
                        (patient_id, doctor_id, appt_date, appt_time, status, self.selected_appointment_id)
                    )
                    msg = "Appointment updated successfully!"
                else:
                    # Insert New Appointment
                    cursor.execute(
                        """
                        INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, status) 
                        VALUES (%s, %s, %s, %s, %s)
                        """,
                        (patient_id, doctor_id, appt_date, appt_time, status)
                    )
                    msg = "Appointment booked successfully!"

            QMessageBox.information(self, "Success", msg)
            self.clear_form()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Booking failed: {e}")

    def cancel_appointment(self):
        """
        Fast cancel function to set status to 'Cancelled' instead of outright deleting.
        """
        if not self.selected_appointment_id:
            return

        try:
            with DatabaseConnection() as cursor:
                cursor.execute(
                    "UPDATE appointments SET status = 'Cancelled' WHERE appointment_id = %s",
                    (self.selected_appointment_id,)
                )
            QMessageBox.information(self, "Success", f"Appointment ID {self.selected_appointment_id} has been cancelled.")
            self.clear_form()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to cancel appointment: {e}")

    def delete_appointment(self):
        if not self.selected_appointment_id:
            return

        confirm = QMessageBox.question(
            self, "Delete Confirmation",
            f"Are you sure you want to permanently delete appointment record ID: {self.selected_appointment_id}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirm == QMessageBox.StandardButton.Yes:
            try:
                with DatabaseConnection() as cursor:
                    cursor.execute("DELETE FROM appointments WHERE appointment_id = %s", (self.selected_appointment_id,))
                QMessageBox.information(self, "Success", "Appointment record deleted successfully.")
                self.clear_form()
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Database Error", f"Failed to delete record: {e}")

    def on_row_selected(self):
        selected_items = self.table.selectedItems()
        if not selected_items:
            self.clear_selection()
            return

        row = selected_items[0].row()
        self.selected_appointment_id = int(self.table.item(row, 0).text())
        
        # Retrieve stored IDs from the 6th index column text
        details = self.table.item(row, 6).text()
        # Format is "P-ID: X / D-ID: Y"
        p_id = int(details.split("/")[0].split(":")[1].strip())
        d_id = int(details.split("/")[1].split(":")[1].strip())

        # Set dropdown values matching the selected record
        self.set_combobox_to_data(self.patient_combo, p_id)
        self.set_combobox_to_data(self.doctor_combo, d_id)

        # Set Date and Time
        date_parts = [int(x) for x in self.table.item(row, 3).text().split("-")]
        self.date_input.setDate(QDate(date_parts[0], date_parts[1], date_parts[2]))
        
        time_parts = [int(x) for x in self.table.item(row, 4).text().split(":")]
        self.time_input.setTime(QTime(time_parts[0], time_parts[1], time_parts[2]))
        
        # Set Status
        self.status_combo.setCurrentText(self.table.item(row, 5).text())

        # Change Button text and state
        self.btn_book.setText("Save Changes")
        self.btn_book.setObjectName("successBtn")
        self.btn_cancel_appt.setEnabled(True)
        self.btn_delete.setEnabled(True)

    def set_combobox_to_data(self, combobox, data_value):
        for i in range(combobox.count()):
            if combobox.itemData(i) == data_value:
                combobox.setCurrentIndex(i)
                return

    def clear_selection(self):
        self.selected_appointment_id = None
        self.btn_book.setText("Book Appointment")
        self.btn_cancel_appt.setEnabled(False)
        self.btn_delete.setEnabled(False)

    def clear_form(self):
        if self.patient_combo.count() > 0:
            self.patient_combo.setCurrentIndex(0)
        if self.doctor_combo.count() > 0:
            self.doctor_combo.setCurrentIndex(0)
        self.date_input.setDate(QDate.currentDate())
        self.time_input.setTime(QTime.currentTime())
        self.status_combo.setCurrentIndex(0)
        self.table.clearSelection()
        self.clear_selection()
