import os
import sys
import mysql.connector
from mysql.connector import Error

# Add project root to sys.path to allow absolute imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.db_connection import get_connection

def run_setup():
    print("Starting database setup...")
    
    # Path to SQL file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sql_file_path = os.path.abspath(os.path.join(current_dir, '..', 'sql', 'hospital_db.sql'))
    
    if not os.path.exists(sql_file_path):
        print(f"Error: SQL schema file not found at {sql_file_path}")
        return False
        
    try:
        # Connect to MySQL server first (without database name, to create it)
        conn = get_connection(include_db=False)
        cursor = conn.cursor()
        
        # Read the SQL file
        with open(sql_file_path, 'r', encoding='utf-8') as f:
            sql_content = f.read()
            
        # Split and clean queries
        print("Executing schema queries...")
        queries = sql_content.split(';')
        for query in queries:
            cleaned_query = query.strip()
            if cleaned_query:
                cursor.execute(cleaned_query)
                
        conn.commit()
        cursor.close()
        conn.close()
        print("Database setup completed successfully!")
        return True
        
    except Error as e:
        print(f"Database setup failed: {e}")
        return False

if __name__ == '__main__':
    run_setup()
