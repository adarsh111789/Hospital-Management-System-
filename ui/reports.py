import os
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QMessageBox, QFileDialog, QGridLayout
)
from database.db_connection import DatabaseConnection
from reports.pdf_generator import generate_pdf_report

class ReportsWidget(QWidget):
    def __init__(self, username="Admin", parent=None):
        super().__init__(parent)
        self.username = username
        self.init_ui()
        self.load_data()

    def init_ui(self):
        # Layout container
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(25)

        # Title Card
        title_card = QFrame()
        title_card.setObjectName("cardFrame")
        tc_layout = QVBoxLayout(title_card)
        tc_layout.setContentsMargins(20, 20, 20, 20)
        
        tc_title = QLabel("System Reports & Analytics")
        tc_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #ffffff;")
        
        tc_desc = QLabel(
            "View real-time statistics of the CareStream Hospital Management System. "
            "You can export a comprehensive PDF summary report for administrative or auditing purposes."
        )
        tc_desc.setWordWrap(True)
        tc_desc.setStyleSheet("color: #9ca3af; line-height: 1.4;")
        
        tc_layout.addWidget(tc_title)
        tc_layout.addWidget(tc_desc)
        layout.addWidget(title_card)

        # Statistics Cards Grid (Visual summary)
        grid_frame = QFrame()
        grid_frame.setObjectName("cardFrame")
        grid_layout = QVBoxLayout(grid_frame)
        grid_layout.setContentsMargins(20, 20, 20, 20)
        
        grid_title = QLabel("Database Live Summary")
        grid_title.setStyleSheet("font-size: 15px; font-weight: bold; color: #ffffff; margin-bottom: 10px;")
        grid_layout.addWidget(grid_title)

        grid = QGridLayout()
        grid.setSpacing(15)

        # Patients Card
        self.card_p = QFrame()
        self.card_p.setObjectName("patientReportCard")
        cp_layout = QVBoxLayout(self.card_p)
        cp_lbl = QLabel("Total Registered Patients")
        cp_lbl.setStyleSheet("color: #9ca3af; font-size: 12px;")
        self.val_p = QLabel("0")
        self.val_p.setStyleSheet("font-size: 32px; font-weight: bold; color: #ffffff;")
        cp_layout.addWidget(cp_lbl)
        cp_layout.addWidget(self.val_p)
        grid.addWidget(self.card_p, 0, 0)

        # Doctors Card
        self.card_d = QFrame()
        self.card_d.setObjectName("doctorReportCard")
        cd_layout = QVBoxLayout(self.card_d)
        cd_lbl = QLabel("Total Active Doctors")
        cd_lbl.setStyleSheet("color: #9ca3af; font-size: 12px;")
        self.val_d = QLabel("0")
        self.val_d.setStyleSheet("font-size: 32px; font-weight: bold; color: #ffffff;")
        cd_layout.addWidget(cd_lbl)
        cd_layout.addWidget(self.val_d)
        grid.addWidget(self.card_d, 0, 1)

        # Appointments Card
        self.card_a = QFrame()
        self.card_a.setObjectName("appointmentReportCard")
        ca_layout = QVBoxLayout(self.card_a)
        ca_lbl = QLabel("Total Booked Appointments")
        ca_lbl.setStyleSheet("color: #9ca3af; font-size: 12px;")
        self.val_a = QLabel("0")
        self.val_a.setStyleSheet("font-size: 32px; font-weight: bold; color: #ffffff;")
        ca_layout.addWidget(ca_lbl)
        ca_layout.addWidget(self.val_a)
        grid.addWidget(self.card_a, 0, 2)

        grid_layout.addLayout(grid)
        layout.addWidget(grid_frame)

        # PDF Export Actions Panel
        action_card = QFrame()
        action_card.setObjectName("cardFrame")
        ac_layout = QVBoxLayout(action_card)
        ac_layout.setContentsMargins(25, 25, 25, 25)
        ac_layout.setSpacing(15)

        ac_title = QLabel("Generate Reports")
        ac_title.setStyleSheet("font-size: 15px; font-weight: bold; color: #ffffff;")
        ac_layout.addWidget(ac_title)

        ac_text = QLabel("Click the button below to generate a formatted PDF document containing system statistics and active schedules.")
        ac_text.setStyleSheet("color: #9ca3af;")
        ac_layout.addWidget(ac_text)

        self.btn_generate_pdf = QPushButton("📄   Export System Summary PDF")
        self.btn_generate_pdf.setObjectName("successBtn")
        self.btn_generate_pdf.setFixedHeight(45)
        self.btn_generate_pdf.clicked.connect(self.export_pdf_report)
        ac_layout.addWidget(self.btn_generate_pdf)

        layout.addWidget(action_card)
        layout.addStretch()

        self.setLayout(layout)

    def load_data(self):
        """
        Retrieves live system totals to populate UI labels.
        """
        try:
            with DatabaseConnection() as cursor:
                cursor.execute("SELECT COUNT(*) as count FROM patients")
                p_count = cursor.fetchone()['count']
                
                cursor.execute("SELECT COUNT(*) as count FROM doctors")
                d_count = cursor.fetchone()['count']
                
                cursor.execute("SELECT COUNT(*) as count FROM appointments")
                a_count = cursor.fetchone()['count']
                
            self.val_p.setText(str(p_count))
            self.val_d.setText(str(d_count))
            self.val_a.setText(str(a_count))
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to retrieve stats: {e}")

    def export_pdf_report(self):
        """
        Triggers QFileDialog and generates the PDF report using our report generator.
        """
        # Suggest a default file path in user's home/Documents folder
        suggested_filename = f"HMS_System_Report.pdf"
        
        filepath, _ = QFileDialog.getSaveFileName(
            self,
            "Save System Report PDF",
            suggested_filename,
            "PDF Files (*.pdf)"
        )
        
        if filepath:
            try:
                # Disable button while writing
                self.btn_generate_pdf.setEnabled(False)
                self.btn_generate_pdf.setText("Generating Report... Please wait.")
                
                # Call report generator
                success = generate_pdf_report(filepath, generated_by=self.username)
                
                if success:
                    QMessageBox.information(
                        self, "Report Exported",
                        f"System report was compiled and saved successfully to:\n{filepath}"
                    )
                else:
                    QMessageBox.critical(
                        self, "Report Failed",
                        "ReportLab failed to generate the PDF file. Check logs."
                    )
            except Exception as e:
                QMessageBox.critical(
                    self, "Export Error",
                    f"An error occurred while exporting the report:\n{e}"
                )
            finally:
                # Reset button
                self.btn_generate_pdf.setEnabled(True)
                self.btn_generate_pdf.setText("📄   Export System Summary PDF")
                self.load_data() # Refresh in case totals changed
