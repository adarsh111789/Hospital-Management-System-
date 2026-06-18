import os
import sys
import random
from datetime import datetime, timedelta

# Add parent path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db_connection import DatabaseConnection

def insert_dummy_records():
    print("Populating database with realistic Indian dummy records...")
    
    # 1. 10 Doctors data (Indian Names)
    doctors = [
        ("Dr. Rajesh Sharma", "Cardiology", "+91 98230 45678", "r.sharma@carestream.org"),
        ("Dr. Priya Patel", "Pediatrics", "+91 98980 12345", "p.patel@carestream.org"),
        ("Dr. Amit Verma", "Orthopedics", "+91 97110 98765", "a.verma@carestream.org"),
        ("Dr. Sunita Rao", "Neurology", "+91 94440 54321", "s.rao@carestream.org"),
        ("Dr. Vikram Malhotra", "Dermatology", "+91 98100 88888", "v.malhotra@carestream.org"),
        ("Dr. Ananya Sen", "Oncology", "+91 98300 77777", "a.sen@carestream.org"),
        ("Dr. Sanjay Joshi", "Psychiatry", "+91 92230 66666", "s.joshi@carestream.org"),
        ("Dr. Neha Kapoor", "Ophthalmology", "+91 99300 55555", "n.kapoor@carestream.org"),
        ("Dr. Arvind Swamy", "General Surgery", "+91 98440 44444", "a.swamy@carestream.org"),
        ("Dr. Meera Nair", "Gynecology", "+91 98450 33333", "m.nair@carestream.org")
    ]

    # 2. 25 Patients data (Indian Names)
    patients = [
        ("Aarav Mehta", 28, "Male", "+91 98200 11111", "Flat 402, Shiv Shakti Apts, Bandra, Mumbai"),
        ("Diya Sharma", 45, "Female", "+91 98110 22222", "House 12, Block C, Vasant Kunj, New Delhi"),
        ("Rohan Gupta", 12, "Male", "+91 97170 33333", "A-45, Sector 62, Noida, UP"),
        ("Deepika Iyer", 32, "Female", "+91 98400 44444", "23 Third Cross St, Indiranagar, Bangalore"),
        ("Kabir Bansal", 50, "Male", "+91 93130 55555", "Plot 108, Jubilee Hills, Hyderabad"),
        ("Kavya Reddy", 24, "Female", "+91 98850 66666", "Flat 12B, Skyline Apts, Gachibowli, Hyderabad"),
        ("Vihaan Joshi", 67, "Male", "+91 92250 77777", "Apartment 7, Kothrud Heights, Pune, Maharashtra"),
        ("Ananya Nair", 19, "Female", "+91 98470 88888", "Leela Bhavan, MG Road, Ernakulam, Kerala"),
        ("Sneha Kulkarni", 39, "Female", "+91 98220 99999", "Bungalow 3, Prabhat Road, Pune"),
        ("Aditya Roy", 30, "Male", "+91 98310 12345", "12/1 Ballygunge Circular Rd, Kolkata, WB"),
        ("Pooja Hegde", 29, "Female", "+91 99200 54321", "Flat 501, Sea Breeze, Juhu, Mumbai"),
        ("Arjun Kapoor", 34, "Male", "+91 98100 24680", "H-15, Rajouri Garden, New Delhi"),
        ("Rahul Dravid", 48, "Male", "+91 98450 13579", "18/2, Sadashivanagar, Bangalore, Karnataka"),
        ("Priyanka Shah", 33, "Female", "+91 98250 98765", "A-302, Green Acres, Satellite, Ahmedabad"),
        ("Dev Patel", 26, "Male", "+91 98920 11223", "Flat 9, Colaba Chambers, Colaba, Mumbai"),
        ("Kiara Advani", 25, "Female", "+91 99300 44556", "Bungalow 7, Carter Road, Bandra, Mumbai"),
        ("Siddharth Malhotra", 31, "Male", "+91 98110 99887", "D-12, Greater Kailash II, New Delhi"),
        ("Varun Dhawan", 27, "Male", "+91 98200 77665", "Flat 101, Oceanic Towers, Juhu, Mumbai"),
        ("Yashasvi Jaiswal", 22, "Male", "+91 96190 55443", "Yashasvi Academy, Santacruz, Mumbai"),
        ("Tanvi Azmi", 55, "Female", "+91 98210 22334", "Plot 45, Lonavala Road, Pune"),
        ("Sai Kiran", 38, "Male", "+91 98490 66778", "2-45/A, Madhapur, Hyderabad, TS"),
        ("Ishaan Verma", 17, "Male", "+91 98180 88990", "House 77, Sector 15, Gurgaon, HR"),
        ("Shruti Hassan", 31, "Female", "+91 98410 11224", "10 Cenotaph Road, Teynampet, Chennai"),
        ("Riya Sen", 28, "Female", "+91 98300 55667", "Block B, Salt Lake, Kolkata"),
        ("Zachariah John", 60, "Male", "+91 94470 12345", "Grace Cottage, Kottayam, Kerala")
    ]

    try:
        with DatabaseConnection() as cursor:
            # Clear existing patients, doctors, appointments to start clean
            print("Clearing old records...")
            cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
            cursor.execute("TRUNCATE TABLE appointments;")
            cursor.execute("TRUNCATE TABLE patients;")
            cursor.execute("TRUNCATE TABLE doctors;")
            cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")
            
            # Insert Doctors
            print("Inserting doctors...")
            inserted_doctor_ids = []
            for name, spec, phone, email in doctors:
                clean_name = name.replace("Dr. ", "")
                cursor.execute(
                    "INSERT INTO doctors (doctor_name, specialization, phone, email) VALUES (%s, %s, %s, %s)",
                    (clean_name, spec, phone, email)
                )
                inserted_doctor_ids.append(cursor.lastrowid)

            # Insert Patients
            print("Inserting patients...")
            inserted_patient_ids = []
            for name, age, gender, phone, address in patients:
                cursor.execute(
                    "INSERT INTO patients (patient_name, age, gender, phone, address) VALUES (%s, %s, %s, %s, %s)",
                    (name, age, gender, phone, address)
                )
                inserted_patient_ids.append(cursor.lastrowid)

            # Generate 15 Appointments
            print("Inserting appointments...")
            statuses = ["Scheduled", "Completed", "Cancelled"]
            today = datetime.now()

            for i in range(15):
                patient_id = random.choice(inserted_patient_ids)
                doctor_id = random.choice(inserted_doctor_ids)
                
                # Appointments can be randomly scheduled within +/- 15 days
                days_delta = random.randint(-15, 15)
                appt_date = (today + timedelta(days=days_delta)).strftime("%Y-%m-%d")
                
                # Random appointment hour (9 AM to 5 PM)
                appt_time = f"{random.randint(9, 17):02d}:{random.choice([0, 30]):02d}:00"
                status = random.choice(statuses)
                
                cursor.execute(
                    """
                    INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, status) 
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (patient_id, doctor_id, appt_date, appt_time, status)
                )
                
        print("[OK] Database successfully seeded with 50 Indian test records!")
        return True

    except Exception as e:
        print(f"Error inserting dummy data: {e}")
        return False

if __name__ == "__main__":
    insert_dummy_records()
