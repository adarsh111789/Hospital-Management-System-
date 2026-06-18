import mysql.connector
from mysql.connector import Error
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Adarsh@9892',
    'database': 'hospital_db'
}

def get_connection(include_db=True):
    """
    Establish a connection to the MySQL server.
    If include_db is True, it attempts to connect to the hospital_db database.
    """
    config = DB_CONFIG.copy()
    if not include_db:
        config.pop('database', None)
        
    try:
        connection = mysql.connector.connect(**config)
        return connection
    except Error as e:
        logging.error(f"Error connecting to MySQL: {e}")
        raise e

class DatabaseConnection:
    """
    Context manager for database connections and transactions.
    Automatically commits on success and rolls back on exception.
    """
    def __init__(self):
        self.conn = None
        self.cursor = None

    def __enter__(self):
        self.conn = get_connection()
        self.cursor = self.conn.cursor(dictionary=True) # Return results as dict
        return self.cursor

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            if exc_type is not None:
                self.conn.rollback()
                logging.error(f"Transaction rolled back due to error: {exc_val}")
            else:
                self.conn.commit()
            self.conn.close()
        return False # Propagate exceptions
