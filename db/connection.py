import psycopg2
from psycopg2.extensions import connection
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
    "dbname": "inventory",
    "user": "lekbi",
    "password": "xxxxx",
    "host": "localhost",
    "port": 5432
}

def get_connection() -> connection:
    """
    Creates and returns a new database connection
    """
    conn = psycopg2.connect(**DB_CONFIG)
    return conn

def execute_query(query, params=None, fetch=False, fetchone=False):
    """
    Uility function to execute SQL safely.
    """
    conn = None
    try:
        conn = get_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        cur.execute(query, params or ())

        result = None

        if fetch:
            result = cur.fetchall()
        elif fetchone:
            result = cur.fetchone()
        
        conn.commit()
        cur.close()

        return result
    
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"Database error: {e}")
        return None
    
    finally:
        if conn:
            conn.close()