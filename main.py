import os
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import QSize, Qt

# Ensure local directories can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ui.theme import apply_theme
from ui.login import LoginWidget
from ui.dashboard import DashboardWidget
from ui.patient import PatientWidget
from ui.doctor import DoctorWidget
from ui.appointment import AppointmentWidget
from ui.reports import ReportsWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CareStream HMS - Sign In")
        
        # Set App Window Icon
        logo_path = os.path.abspath(os.path.join(os.path.dirname(__file__), 'assets', 'logo.png'))
        if os.path.exists(logo_path):
            self.setWindowIcon(QIcon(logo_path))

        # Central stacked widget to swap between Login and Dashboard
        self.central_stack = QStackedWidget()
        self.setCentralWidget(self.central_stack)

        # Start with login screen
        self.show_login_screen()

    def show_login_screen(self):
        # Clean up any existing widgets in the stack to prevent memory leaks
        while self.central_stack.count() > 0:
            widget = self.central_stack.widget(0)
            self.central_stack.removeWidget(widget)
            widget.deleteLater()

        # Initialize Login UI
        self.login_widget = LoginWidget(self)
        self.login_widget.login_successful.connect(self.transition_to_dashboard)
        self.central_stack.addWidget(self.login_widget)
        
        # Set window size appropriate for login
        self.setMinimumSize(QSize(450, 600))
        self.resize(500, 650)
        
        # Center the login window on screen
        self.center_window()

    def transition_to_dashboard(self, username, role):
        # Initialize Dashboard
        self.dashboard_widget = DashboardWidget(username, role, self)
        self.dashboard_widget.logout_requested.connect(self.show_login_screen)

        # Initialize sub-management widgets
        self.patient_widget = PatientWidget(self)
        self.doctor_widget = DoctorWidget(self)
        self.appointment_widget = AppointmentWidget(self)
        self.reports_widget = ReportsWidget(username, self)

        # Inject sub-management widgets into the dashboard stacked panel
        self.dashboard_widget.add_management_widgets(
            self.patient_widget,
            self.doctor_widget,
            self.appointment_widget,
            self.reports_widget
        )

        # Add dashboard to main stack and activate it
        self.central_stack.addWidget(self.dashboard_widget)
        self.central_stack.setCurrentWidget(self.dashboard_widget)

        # Update window title and size for dashboard view
        self.setWindowTitle("CareStream Hospital Management System")
        self.setMinimumSize(QSize(1100, 720))
        self.resize(1200, 800)
        self.center_window()

    def center_window(self):
        # Centers the window on the active monitor screen
        frame_geom = self.frameGeometry()
        screen = QApplication.primaryScreen()
        if screen:
            screen_center = screen.availableGeometry().center()
            frame_geom.moveCenter(screen_center)
            self.move(frame_geom.topLeft())

def main():
    # Setup PyQt Application
    app = QApplication(sys.argv)
    
    # Enable High DPI scaling
    app.setAttribute(Qt.ApplicationAttribute.AA_DontShowIconsInMenus, False)
    
    # Apply global dark theme stylesheet
    apply_theme(app)
    
    # Launch main window
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
