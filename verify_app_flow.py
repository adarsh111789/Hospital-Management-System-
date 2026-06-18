import sys
import os
import unittest
from unittest.mock import patch
from PyQt6.QtWidgets import QApplication, QMessageBox, QTableWidgetItem
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtTest import QTest

# Add project path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import MainWindow
from database.db_connection import DatabaseConnection

class TestHospitalManagementSystem(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Create QApp instance if not already active
        cls.app = QApplication.instance()
        if cls.app is None:
            cls.app = QApplication(sys.argv)
            
    def setUp(self):
        # Initialize the Main Window
        self.window = MainWindow()

    def tearDown(self):
        self.window.close()
        self.window.deleteLater()

    @patch('PyQt6.QtWidgets.QMessageBox.information')
    @patch('PyQt6.QtWidgets.QMessageBox.warning')
    @patch('PyQt6.QtWidgets.QMessageBox.critical')
    def test_full_application_flow(self, mock_critical, mock_warning, mock_info):
        print("\n--- Starting Programmatic Integration Test ---")
        
        # 1. VERIFY LOGIN SCREEN INITIAL STATE
        login_w = self.window.login_widget
        self.assertIsNotNone(login_w, "Login widget should be initialized.")
        self.assertEqual(self.window.central_stack.currentWidget(), login_w, "App should start on the login screen.")
        print("[PASS] Login screen initialized successfully.")

        # 2. TEST INVALID AUTHENTICATION
        login_w.username_input.setText("wrong_user")
        login_w.password_input.setText("wrong_password")
        login_w.handle_login()
        mock_critical.assert_called_with(login_w, "Authentication Failed", "Invalid username or password.")
        self.assertEqual(self.window.central_stack.currentWidget(), login_w, "Should remain on login screen after failed login.")
        print("[PASS] Invalid authentication properly rejected.")

        # 3. TEST VALID LOGIN & TRANSITION TO DASHBOARD
        login_w.username_input.setText("admin")
        login_w.password_input.setText("admin123")
        
        # Trigger login
        login_w.handle_login()
        mock_info.assert_called_with(login_w, "Success", "Welcome back, admin (Admin)!")
        
        # Confirm Transition
        dash_w = self.window.dashboard_widget
        self.assertIsNotNone(dash_w, "Dashboard widget should be initialized on successful login.")
        self.assertEqual(self.window.central_stack.currentWidget(), dash_w, "Active view should transition to Dashboard.")
        print("[PASS] Transition to Main Dashboard successful.")

        # 4. VERIFY LIVE STATS CARDS POPULATED
        dash_w.refresh_metrics()
        self.assertNotEqual(dash_w.lbl_patient_count.text(), "0", "Total Patients card should show seeded counts.")
        print(f"[PASS] Dashboard Overview stats loaded live. Patients count: {dash_w.lbl_patient_count.text()}")

        # 5. TEST PATIENT TAB LOADING & SEARCH
        dash_w.switch_view(1) # Tab index 1: Patients
        patient_w = self.window.patient_widget
        self.assertGreater(patient_w.table.rowCount(), 0, "Patient table should populate from database.")
        
        # Search a specific name
        patient_w.search_input.setText("Aarav")
        self.assertEqual(patient_w.table.rowCount(), 1, "Search for 'Aarav' should return exactly 1 patient.")
        self.assertEqual(patient_w.table.item(0, 1).text(), "Aarav Mehta", "Row name should match search query.")
        
        # Reset search
        patient_w.search_input.clear()
        print("[PASS] Patient tab CRUD data loading and live searching verified.")

        # 6. TEST DOCTOR TAB LOADING
        dash_w.switch_view(2) # Tab index 2: Doctors
        doctor_w = self.window.doctor_widget
        self.assertGreater(doctor_w.table.rowCount(), 0, "Doctor table should populate from database.")
        print("[PASS] Doctor tab records loading verified.")

        # 7. TEST APPOINTMENT TAB LOADING
        dash_w.switch_view(3) # Tab index 3: Appointments
        appt_w = self.window.appointment_widget
        self.assertGreater(appt_w.table.rowCount(), 0, "Appointments table should populate from database.")
        
        # Verify FK dropdown population
        self.assertGreater(appt_w.patient_combo.count(), 0, "Patient dropdown should hold active list.")
        self.assertGreater(appt_w.doctor_combo.count(), 0, "Doctor dropdown should hold active list.")
        print("[PASS] Appointment scheduler dropdowns and database queries verified.")

        # 8. TEST REPORTS VIEW & PDF FILE GENERATION
        dash_w.switch_view(4) # Tab index 4: Reports
        reports_w = self.window.reports_widget
        self.assertEqual(reports_w.val_p.text(), dash_w.lbl_patient_count.text(), "Reports dashboard stats should match overview.")
        
        # Mock file dialog to automatically return a temporary path on Desktop
        test_pdf_path = os.path.abspath(os.path.join(os.environ['USERPROFILE'], 'Desktop', 'HMS_Integration_Test_Report.pdf'))
        
        # Clear previous test PDF if exists
        if os.path.exists(test_pdf_path):
            os.remove(test_pdf_path)
            
        with patch('PyQt6.QtWidgets.QFileDialog.getSaveFileName', return_value=(test_pdf_path, '')):
            reports_w.export_pdf_report()
            
        self.assertTrue(os.path.exists(test_pdf_path), "PDF Report should be compiled and saved to disk.")
        print(f"[PASS] ReportLab PDF generation verified. Test PDF saved at: {test_pdf_path}")
        
        # Clean up test PDF
        if os.path.exists(test_pdf_path):
            os.remove(test_pdf_path)

        # 9. TEST LOGOUT FLOW
        with patch('PyQt6.QtWidgets.QMessageBox.question', return_value=QMessageBox.StandardButton.Yes):
            dash_w.handle_logout()
            
        self.assertEqual(self.window.central_stack.currentWidget(), self.window.login_widget, "Should transition back to login on logout.")
        print("[PASS] Logout flow verified.")
        print("-----------------------------------------------")
        print("[OK] ALL APPLICATION INTEGRATION TESTS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    unittest.main()
