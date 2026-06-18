import os
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QStackedWidget, QGridLayout, QMessageBox
)
from PyQt6.QtGui import QPixmap
from database.db_connection import DatabaseConnection

class DashboardWidget(QWidget):
    # Signal emitted when logging out
    logout_requested = pyqtSignal()

    def __init__(self, username, role, parent=None):
        super().__init__(parent)
        self.username = username
        self.role = role
        self.init_ui()

    def init_ui(self):
        # Main layout is horizontal (Sidebar + Content Pane)
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ----------------- SIDEBAR -----------------
        sidebar = QFrame()
        sidebar.setObjectName("sidebarFrame")
        sidebar.setFixedWidth(240)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(15, 25, 15, 25)
        sidebar_layout.setSpacing(10)

        # Header Info (App Logo + Name)
        brand_layout = QHBoxLayout()
        self.logo_label = QLabel()
        logo_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'assets', 'logo.png'))
        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            scaled_pix = pixmap.scaled(32, 32, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
            self.logo_label.setPixmap(scaled_pix)
        else:
            self.logo_label.setText("🏥")
            self.logo_label.setStyleSheet("font-size: 22px;")
            
        brand_label = QLabel("CareStream")
        brand_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #ffffff;")
        brand_layout.addWidget(self.logo_label)
        brand_layout.addWidget(brand_label)
        brand_layout.addStretch()
        sidebar_layout.addLayout(brand_layout)

        # Divider line
        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setFrameShadow(QFrame.Shadow.Sunken)
        divider.setStyleSheet("background-color: #222226; max-height: 1px; margin-top: 10px; margin-bottom: 15px;")
        sidebar_layout.addWidget(divider)

        # User Profile info
        profile_frame = QFrame()
        profile_frame.setStyleSheet("background-color: #1a1a1e; border: 1px solid #222226; border-radius: 6px; padding: 10px;")
        profile_layout = QVBoxLayout(profile_frame)
        profile_layout.setSpacing(2)
        
        user_lbl = QLabel(f"👤 {self.username}")
        user_lbl.setStyleSheet("font-weight: bold; color: #ffffff; font-size: 13px;")
        role_lbl = QLabel(self.role)
        role_lbl.setStyleSheet("color: #3b82f6; font-size: 11px; font-weight: 600; text-transform: uppercase;")
        
        profile_layout.addWidget(user_lbl)
        profile_layout.addWidget(role_lbl)
        sidebar_layout.addWidget(profile_frame)
        
        sidebar_layout.addSpacing(15)

        # Navigation Buttons (Checkable, Mutually Exclusive)
        self.nav_buttons = []
        
        self.btn_overview = QPushButton("🏠  Dashboard Overview")
        self.btn_patients = QPushButton("👥  Patient Management")
        self.btn_doctors = QPushButton("👨‍⚕️  Doctor Management")
        self.btn_appointments = QPushButton("📅  Appointments")
        self.btn_reports = QPushButton("📊  Reports & Statistics")
        
        buttons = [
            self.btn_overview,
            self.btn_patients,
            self.btn_doctors,
            self.btn_appointments,
            self.btn_reports
        ]
        
        for idx, btn in enumerate(buttons):
            btn.setObjectName("sidebarBtn")
            btn.setCheckable(True)
            btn.setAutoExclusive(True)
            btn.clicked.connect(lambda checked, i=idx: self.switch_view(i))
            sidebar_layout.addWidget(btn)
            self.nav_buttons.append(btn)

        # Default selection
        self.btn_overview.setChecked(True)

        sidebar_layout.addStretch()

        # Logout Button
        self.btn_logout = QPushButton("🚪  Logout")
        self.btn_logout.setObjectName("secondaryBtn")
        self.btn_logout.setFixedHeight(35)
        self.btn_logout.clicked.connect(self.handle_logout)
        sidebar_layout.addWidget(self.btn_logout)

        main_layout.addWidget(sidebar)

        # ----------------- CONTENT CONTAINER -----------------
        content_area = QFrame()
        content_layout = QVBoxLayout(content_area)
        content_layout.setContentsMargins(20, 20, 20, 20)
        content_layout.setSpacing(20)

        # Main Header (Title + Live status indicator)
        header_layout = QHBoxLayout()
        self.header_title = QLabel("Dashboard Overview")
        self.header_title.setObjectName("titleLabel")
        
        status_lbl = QLabel("● Database Connected")
        status_lbl.setStyleSheet("color: #10b981; font-size: 12px; font-weight: 600;")
        
        header_layout.addWidget(self.header_title)
        header_layout.addStretch()
        header_layout.addWidget(status_lbl)
        content_layout.addLayout(header_layout)

        # QStackedWidget to host the main screens
        self.stacked_widget = QStackedWidget()
        
        # Screen 0: Overview Widgets (Cards grid)
        self.overview_widget = QWidget()
        self.init_overview_ui()
        self.stacked_widget.addWidget(self.overview_widget)

        content_layout.addWidget(self.stacked_widget)
        main_layout.addWidget(content_area)
        self.setLayout(main_layout)

        # Initial metrics refresh
        self.refresh_metrics()

    def init_overview_ui(self):
        layout = QVBoxLayout(self.overview_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)

        welcome_card = QFrame()
        welcome_card.setObjectName("cardFrame")
        wc_layout = QVBoxLayout(welcome_card)
        wc_layout.setContentsMargins(20, 20, 20, 20)
        wc_title = QLabel(f"Hello, {self.username}!")
        wc_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #ffffff;")
        wc_text = QLabel("Welcome to the Hospital Management System dashboard. Access various sections using the navigation panel on the left.")
        wc_text.setStyleSheet("color: #9ca3af; line-height: 1.4;")
        wc_layout.addWidget(wc_title)
        wc_layout.addWidget(wc_text)
        layout.addWidget(welcome_card)

        # Metrics Cards Grid
        grid = QGridLayout()
        grid.setSpacing(15)

        # Metric 1: Patients
        self.card_patients = QFrame()
        self.card_patients.setObjectName("patientMetricCard")
        cp_layout = QVBoxLayout(self.card_patients)
        cp_title = QLabel("Total Patients")
        cp_title.setObjectName("metricTitle")
        self.lbl_patient_count = QLabel("0")
        self.lbl_patient_count.setObjectName("metricValue")
        cp_layout.addWidget(cp_title)
        cp_layout.addWidget(self.lbl_patient_count)
        grid.addWidget(self.card_patients, 0, 0)

        # Metric 2: Doctors
        self.card_doctors = QFrame()
        self.card_doctors.setObjectName("doctorMetricCard")
        cd_layout = QVBoxLayout(self.card_doctors)
        cd_title = QLabel("Total Doctors")
        cd_title.setObjectName("metricTitle")
        self.lbl_doctor_count = QLabel("0")
        self.lbl_doctor_count.setObjectName("metricValue")
        cd_layout.addWidget(cd_title)
        cd_layout.addWidget(self.lbl_doctor_count)
        grid.addWidget(self.card_doctors, 0, 1)

        # Metric 3: Appointments
        self.card_appointments = QFrame()
        self.card_appointments.setObjectName("appointmentMetricCard")
        ca_layout = QVBoxLayout(self.card_appointments)
        ca_title = QLabel("Total Appointments")
        ca_title.setObjectName("metricTitle")
        self.lbl_appointment_count = QLabel("0")
        self.lbl_appointment_count.setObjectName("metricValue")
        ca_layout.addWidget(ca_title)
        ca_layout.addWidget(self.lbl_appointment_count)
        grid.addWidget(self.card_appointments, 0, 2)

        layout.addLayout(grid)
        layout.addStretch()

    def add_management_widgets(self, patient_w, doctor_w, appointment_w, reports_w):
        """
        Dynamically adds the CRUD widgets initialized in main.py to the stacked widget.
        """
        self.stacked_widget.addWidget(patient_w)     # Index 1
        self.stacked_widget.addWidget(doctor_w)      # Index 2
        self.stacked_widget.addWidget(appointment_w) # Index 3
        self.stacked_widget.addWidget(reports_w)     # Index 4

    def switch_view(self, index):
        self.stacked_widget.setCurrentIndex(index)
        
        # Update header title based on panel
        titles = {
            0: "Dashboard Overview",
            1: "Patient Management",
            2: "Doctor Management",
            3: "Appointment Scheduler",
            4: "Reports & Analytics"
        }
        self.header_title.setText(titles.get(index, "Hospital Management System"))
        
        # Trigger data refreshes when switching tabs
        self.refresh_metrics()
        
        # Let's call specific refresh routines on child widgets if they exist
        current_widget = self.stacked_widget.widget(index)
        if hasattr(current_widget, "load_data"):
            current_widget.load_data()

    def refresh_metrics(self):
        """
        Queries the database to fetch live stats and updates overview labels.
        """
        try:
            with DatabaseConnection() as cursor:
                # Count patients
                cursor.execute("SELECT COUNT(*) as count FROM patients")
                p_count = cursor.fetchone()['count']
                
                # Count doctors
                cursor.execute("SELECT COUNT(*) as count FROM doctors")
                d_count = cursor.fetchone()['count']
                
                # Count appointments
                cursor.execute("SELECT COUNT(*) as count FROM appointments")
                a_count = cursor.fetchone()['count']
                
            self.lbl_patient_count.setText(str(p_count))
            self.lbl_doctor_count.setText(str(d_count))
            self.lbl_appointment_count.setText(str(a_count))
            
        except Exception as e:
            # We don't want to crash the UI, log it or display a silent error indicator
            print(f"Error fetching dashboard metrics: {e}")

    def handle_logout(self):
        confirm = QMessageBox.question(
            self, "Logout Confirmation",
            "Are you sure you want to log out of HMS?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if confirm == QMessageBox.StandardButton.Yes:
            self.logout_requested.emit()
