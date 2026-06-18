# Modern Dark Theme Stylesheet for Hospital Management System

DARK_THEME_QSS = """
/* Global Styles */
QWidget {
    color: #e5e7eb;
    font-family: "Segoe UI", "Inter", sans-serif;
    font-size: 13px;
}

QMainWindow, QDialog, QStackedWidget {
    background-color: #121214;
}

QLabel, QCheckBox {
    background-color: transparent;
}

/* Scroll Area & Container Panels */
QFrame#cardFrame {
    background-color: #1a1a1e;
    border: 1px solid #2a2a30;
    border-radius: 8px;
}

/* Metric Overview Cards */
QFrame#patientMetricCard {
    background-color: #1a1a1e;
    border: 1px solid #2a2a30;
    border-top: 4px solid #3b82f6;
    border-radius: 8px;
}

QFrame#doctorMetricCard {
    background-color: #1a1a1e;
    border: 1px solid #2a2a30;
    border-top: 4px solid #10b981;
    border-radius: 8px;
}

QFrame#appointmentMetricCard {
    background-color: #1a1a1e;
    border: 1px solid #2a2a30;
    border-top: 4px solid #8b5cf6;
    border-radius: 8px;
}

/* Report Cards */
QFrame#patientReportCard {
    background-color: #16161a;
    border: 1px solid #2a2a30;
    border-left: 4px solid #3b82f6;
    border-radius: 6px;
}

QFrame#doctorReportCard {
    background-color: #16161a;
    border: 1px solid #2a2a30;
    border-left: 4px solid #10b981;
    border-radius: 6px;
}

QFrame#appointmentReportCard {
    background-color: #16161a;
    border: 1px solid #2a2a30;
    border-left: 4px solid #8b5cf6;
    border-radius: 6px;
}

QFrame#sidebarFrame {
    background-color: #16161a;
    border-right: 1px solid #222226;
}

/* Titles and Labels */
QLabel#titleLabel {
    font-size: 22px;
    font-weight: bold;
    color: #ffffff;
    padding-bottom: 5px;
}

QLabel#subtitleLabel {
    font-size: 14px;
    color: #9ca3af;
}

QLabel#metricTitle {
    font-size: 13px;
    color: #9ca3af;
    font-weight: 600;
}

QLabel#metricValue {
    font-size: 28px;
    font-weight: bold;
    color: #3b82f6;
}

/* Input Fields (Line Edit, Text Edit, Combo Box, Spin Box, Date/Time Edit) */
QLineEdit, QTextEdit, QComboBox, QDateEdit, QTimeEdit {
    background-color: #202024;
    border: 1px solid #33333b;
    border-radius: 6px;
    padding: 6px 12px;
    color: #ffffff;
    selection-background-color: #3b82f6;
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QDateEdit:focus, QTimeEdit:focus {
    border: 1px solid #3b82f6;
    background-color: #22222a;
}

QLineEdit:disabled, QComboBox:disabled, QDateEdit:disabled, QTimeEdit:disabled {
    background-color: #16161a;
    color: #6b7280;
    border: 1px solid #222226;
}

/* Combo Box Dropdowns */
QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 25px;
    border-left-width: 0px;
    border-top-right-radius: 6px;
    border-bottom-right-radius: 6px;
}

QComboBox QAbstractItemView {
    background-color: #202024;
    border: 1px solid #33333b;
    selection-background-color: #3b82f6;
    selection-color: #ffffff;
    outline: 0px;
}

/* Checkbox */
QCheckBox {
    spacing: 8px;
    color: #d1d5db;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 1px solid #33333b;
    background-color: #202024;
}

QCheckBox::indicator:checked {
    background-color: #3b82f6;
    border: 1px solid #3b82f6;
    image: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0id2hpdGUiIHdpZHRoPSIxOHB4IiBoZWlnaHQ9IjE4cHgiPjxwYXRoIGQ9Ik0wIDBoMjR2MjRIMFYweiIgZmlsbD0ibm9uZSIvPjxwYXRoIGQ9Ik05IDE2LjJMNC44IDEybC0xLjQgMS40TDkgMTkgMjEgN2wtMS40LTEuNEw5IDE2LjJ6Ii8+PC9zdmc+);
}

/* Buttons */
QPushButton {
    background-color: #2563eb;
    color: #ffffff;
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: 600;
}

QPushButton:hover {
    background-color: #3b82f6;
}

QPushButton:pressed {
    background-color: #1d4ed8;
}

QPushButton:disabled {
    background-color: #1e1e24;
    color: #6b7280;
    border: 1px solid #2a2a30;
}

/* Secondary Button (Outline Style) */
QPushButton#secondaryBtn {
    background-color: transparent;
    color: #d1d5db;
    border: 1px solid #4b5563;
}

QPushButton#secondaryBtn:hover {
    background-color: #202024;
    color: #ffffff;
    border: 1px solid #6b7280;
}

QPushButton#secondaryBtn:pressed {
    background-color: #16161a;
}

/* Danger Button */
QPushButton#dangerBtn {
    background-color: #dc2626;
    color: #ffffff;
}

QPushButton#dangerBtn:hover {
    background-color: #ef4444;
}

QPushButton#dangerBtn:pressed {
    background-color: #b91c1c;
}

/* Success Button */
QPushButton#successBtn {
    background-color: #16a34a;
    color: #ffffff;
}

QPushButton#successBtn:hover {
    background-color: #22c55e;
}

QPushButton#successBtn:pressed {
    background-color: #15803d;
}

/* Sidebar Navigation Buttons */
QPushButton#sidebarBtn {
    background-color: transparent;
    color: #9ca3af;
    text-align: left;
    padding: 10px 15px;
    font-size: 14px;
    font-weight: normal;
    border-radius: 6px;
}

QPushButton#sidebarBtn:hover {
    background-color: #202024;
    color: #ffffff;
}

QPushButton#sidebarBtn:checked {
    background-color: #2563eb;
    color: #ffffff;
    font-weight: bold;
}

/* Table Widget styling */
QTableWidget {
    background-color: #1a1a1e;
    border: 1px solid #2a2a30;
    gridline-color: #2a2a30;
    border-radius: 6px;
    outline: 0;
}

QTableWidget::item {
    padding: 8px;
    border-bottom: 1px solid #222226;
}

QTableWidget::item:selected {
    background-color: #2563eb;
    color: #ffffff;
}

QHeaderView::section {
    background-color: #16161a;
    color: #9ca3af;
    padding: 8px;
    font-weight: bold;
    border: none;
    border-bottom: 2px solid #2a2a30;
}

QHeaderView::section:horizontal {
    border-right: 1px solid #222226;
}

QScrollBar:vertical {
    border: none;
    background: #121214;
    width: 10px;
    margin: 0px 0 0px 0;
}

QScrollBar::handle:vertical {
    background: #2a2a30;
    min-height: 20px;
    border-radius: 5px;
}

QScrollBar::handle:vertical:hover {
    background: #3b82f6;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    border: none;
    background: none;
}

/* Tab Bar */
QTabBar::tab {
    background: #16161a;
    border: 1px solid #2a2a30;
    padding: 8px 16px;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    color: #9ca3af;
    margin-right: 4px;
}

QTabBar::tab:selected, QTabBar::tab:hover {
    background: #1a1a1e;
    color: #ffffff;
    border-bottom-color: #1a1a1e;
}

QTabBar::tab:selected {
    border-top: 2px solid #3b82f6;
}

/* Dialog styling */
QDialog {
    background-color: #121214;
    border: 1px solid #2a2a30;
}

/* Tooltips */
QToolTip {
    background-color: #202024;
    color: #ffffff;
    border: 1px solid #3b82f6;
    padding: 4px;
    border-radius: 4px;
}
"""

def apply_theme(app):
    """
    Applies the global dark stylesheet to the QApplication instance.
    """
    app.setStyleSheet(DARK_THEME_QSS)
