import hashlib
import os
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QCheckBox, QMessageBox, QFrame
)
from PyQt6.QtGui import QPixmap
from database.db_connection import DatabaseConnection

class LoginWidget(QWidget):
    # Custom signal emitted when login is successful, passing (username, role)
    login_successful = pyqtSignal(str, str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()

    def init_ui(self):
        # Set up a centered layout
        main_layout = QHBoxLayout(self)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Login card container
        card = QFrame()
        card.setObjectName("cardFrame")
        card.setFixedWidth(400)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(35, 45, 35, 45)
        card_layout.setSpacing(20)

        # Logo display
        self.logo_label = QLabel()
        self.logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Look for the logo
        logo_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'assets', 'logo.png'))
        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            # Scale logo beautifully
            scaled_pix = pixmap.scaled(120, 120, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
            self.logo_label.setPixmap(scaled_pix)
        else:
            self.logo_label.setText("🏥")
            self.logo_label.setStyleSheet("font-size: 48px;")

        card_layout.addWidget(self.logo_label)

        # App Title
        title_label = QLabel("CareStream HMS")
        title_label.setObjectName("titleLabel")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(title_label)

        # Subtitle
        sub_label = QLabel("Sign in to your account")
        sub_label.setObjectName("subtitleLabel")
        sub_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(sub_label)

        # Form Fields Frame
        form_frame = QFrame()
        form_layout = QVBoxLayout(form_frame)
        form_layout.setContentsMargins(0, 10, 0, 10)
        form_layout.setSpacing(15)

        # Username Input
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.username_input.setFocus()
        form_layout.addWidget(self.username_input)

        # Password Input
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        form_layout.addWidget(self.password_input)

        # Show password checkbox
        self.show_password_cb = QCheckBox("Show Password")
        self.show_password_cb.stateChanged.connect(self.toggle_password_visibility)
        form_layout.addWidget(self.show_password_cb)

        card_layout.addWidget(form_frame)

        # Login Button
        self.login_btn = QPushButton("Login")
        self.login_btn.setFixedHeight(40)
        self.login_btn.clicked.connect(self.handle_login)
        card_layout.addWidget(self.login_btn)

        main_layout.addWidget(card)
        self.setLayout(main_layout)

    def toggle_password_visibility(self, state):
        if state == Qt.CheckState.Checked.value:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "Validation Error", "Please fill in both Username and Password fields.")
            return

        try:
            # Hash entered password to match stored SHA-256 hash
            password_hash = hashlib.sha256(password.encode('utf-8')).hexdigest()

            with DatabaseConnection() as cursor:
                # Query users table
                cursor.execute(
                    "SELECT username, password, role FROM users WHERE username = %s",
                    (username,)
                )
                user = cursor.fetchone()

            if user and user['password'] == password_hash:
                # Store user details (role) and transition
                role = user['role']
                QMessageBox.information(self, "Success", f"Welcome back, {username} ({role})!")
                self.login_successful.emit(username, role)
            else:
                QMessageBox.critical(self, "Authentication Failed", "Invalid username or password.")
                self.password_input.clear()
                self.password_input.setFocus()

        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Failed to authenticate: {e}")
