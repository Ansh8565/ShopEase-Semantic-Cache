
import sqlite3
from datetime import datetime, timedelta


def get_connection():
    return sqlite3.connect("database/semantic_cache.db")


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cache (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            expires_at TIMESTAMP
        )
    """)

    cursor.execute("PRAGMA table_info(cache)")
    columns = [column[1] for column in cursor.fetchall()]

    if "source" not in columns:
        cursor.execute("""
            ALTER TABLE cache
            ADD COLUMN source TEXT DEFAULT 'LEARNED'
        """)

    connection.commit()
    connection.close()

    print("Database table created successfully!")


def save_cache(question, answer, source="LEARNED"):

    connection = get_connection()
    cursor = connection.cursor()

    expires_at = datetime.now() + timedelta(days=7)

    cursor.execute("""
        INSERT INTO cache (question, answer, expires_at, source)
        VALUES (?, ?, ?, ?)
    """, (question, answer, expires_at, source))

    connection.commit()
    connection.close()


def get_cache(question):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT answer FROM cache
        WHERE question = ?
        AND datetime(expires_at) > datetime('now', 'localtime')
    """, (question,))

    result = cursor.fetchone()
    connection.close()

    return result



def get_all_valid_cache():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT question, answer
        FROM cache
        WHERE datetime(expires_at) > datetime('now', 'localtime')
        AND source = 'FAQ'
    """)

    results = cursor.fetchall()
    connection.close()

    return results


def get_all_learned_cache():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT question, answer
        FROM cache
        WHERE datetime(expires_at) > datetime('now', 'localtime')
        AND source = 'LEARNED'
    """)

    results = cursor.fetchall()
    connection.close()

    return results


def delete_expired():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM cache
        WHERE datetime(expires_at) <= datetime('now', 'localtime')
    """)

    connection.commit()
    connection.close()





def create_logs_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS request_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            status TEXT NOT NULL,
            similarity REAL,
            latency_ms REAL,
            source TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

    print("Request logs table created successfully!")


def log_request(question, status, similarity, latency_ms, source):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO request_logs
        (question, status, similarity, latency_ms, source)
        VALUES (?, ?, ?, ?, ?)
    """, (question, status, similarity, latency_ms, source))

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_table()
    create_logs_table()