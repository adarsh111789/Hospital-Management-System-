import sys
import os

# Add local path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.db_connection import DatabaseConnection

def verify():
    print("Running database structure verification...")
    required_tables = {'users', 'patients', 'doctors', 'appointments'}
    found_tables = set()

    try:
        with DatabaseConnection() as cursor:
            # 1. Check tables
            cursor.execute("SHOW TABLES;")
            tables = cursor.fetchall()
            for t in tables:
                # mysql-connector returns dict keys based on the header, e.g. 'Tables_in_hospital_db'
                table_name = list(t.values())[0]
                found_tables.add(table_name)

            missing_tables = required_tables - found_tables
            if missing_tables:
                print(f"[ERROR] Verification Failed! Missing tables: {missing_tables}")
                return False
            
            print("[OK] All required tables exist.")

            # 2. Check admin user
            cursor.execute("SELECT username, role FROM users WHERE username = 'admin';")
            admin_user = cursor.fetchone()
            if not admin_user:
                print("[ERROR] Verification Failed! Default 'admin' user was not found.")
                return False
            
            print(f"[OK] Default admin user exists with role: {admin_user['role']}")

            # 3. Print stats
            cursor.execute("SELECT COUNT(*) as count FROM patients")
            p_count = cursor.fetchone()['count']
            cursor.execute("SELECT COUNT(*) as count FROM doctors")
            d_count = cursor.fetchone()['count']
            cursor.execute("SELECT COUNT(*) as count FROM appointments")
            a_count = cursor.fetchone()['count']

            print(f"--- System Stats ---")
            print(f"Patients: {p_count}")
            print(f"Doctors: {d_count}")
            print(f"Appointments: {a_count}")
            print("--------------------")

        print("[OK] All database verifications passed! System is ready to run.")
        return True
    except Exception as e:
        print(f"[ERROR] Database connection or verification error: {e}")
        return False

if __name__ == "__main__":
    verify()
