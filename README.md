# CareStream HMS - Hospital Management System

A comprehensive desktop application for managing hospital operations, patient records, doctor schedules, and appointment bookings with PDF report generation.

## Features

- **User Authentication** - Secure login system for hospital staff
- **Patient Management** - Add, update, and manage patient records
- **Doctor Management** - Maintain doctor profiles and specializations
- **Appointment Scheduling** - Book and track patient appointments
- **Dashboard** - Overview of hospital statistics and key metrics
- **PDF Reports** - Generate and export medical reports
- **MySQL Database** - Persistent data storage with relational database

## Tech Stack

- **Frontend:** PyQt6 (Desktop GUI)
- **Database:** MySQL
- **Report Generation:** ReportLab
- **Language:** Python 3.x

## Installation

### Prerequisites
- Python 3.7+
- MySQL Server installed and running
- pip package manager

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd HospitalManagementSystem
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure database connection**
   - Edit `database/db_connection.py` with your MySQL credentials:
   ```python
   config = {
       'host': 'localhost',
       'user': 'your_mysql_user',
       'password': 'your_password',
       'database': 'hospital_db'
   }
   ```

4. **Initialize database**
   ```bash
   python database/database_setup.py
   ```

5. **Insert sample data (optional)**
   ```bash
   python database/insert_dummy_data.py
   ```

6. **Run the application**
   ```bash
   python main.py
   ```

## Project Structure

```
├── main.py                    # Entry point
├── requirements.txt           # Python dependencies
├── database/                  # Database setup and connection
│   ├── database_setup.py     # Initialize database schema
│   ├── db_connection.py      # MySQL connection handler
│   └── insert_dummy_data.py  # Sample data loader
├── sql/                       # SQL schema files
│   └── hospital_db.sql       # Database schema
├── ui/                        # PyQt6 GUI components
│   ├── login.py              # Login screen
│   ├── dashboard.py          # Main dashboard
│   ├── patient.py            # Patient management
│   ├── doctor.py             # Doctor management
│   ├── appointment.py        # Appointment scheduling
│   ├── reports.py            # Report generation
│   └── theme.py              # UI theme styling
├── reports/                   # Report generation modules
│   └── pdf_generator.py      # PDF report creation
└── assets/                    # Images and resources

```

## Usage

1. Launch the application and log in with valid credentials
2. Navigate through the dashboard to access different modules
3. Manage patient, doctor, and appointment information
4. Generate and export PDF reports as needed

## Verification Scripts

Run the included verification scripts to test your setup:
```bash
python verify_setup.py      # Check database connection
python verify_app_flow.py   # Test application workflow
```

## License

This project is licensed under the MIT License.

## Support

For issues or questions, please create an issue in the repository.
