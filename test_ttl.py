
import sqlite3
import tempfile
import os
from datetime import datetime, timedelta


# Create a separate temporary database
with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as temp:
    db_path = temp.name

try:
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE cache (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            expires_at TIMESTAMP
        )
    """)

    # Add one valid entry
    valid_expiry = datetime.now() + timedelta(days=7)

    cursor.execute("""
        INSERT INTO cache (question, answer, expires_at)
        VALUES (?, ?, ?)
    """, (
        "How can I track my order?",
        "Go to My Orders.",
        valid_expiry
    ))

    # Add one expired entry
    expired_time = datetime.now() - timedelta(days=1)

    cursor.execute("""
        INSERT INTO cache (question, answer, expires_at)
        VALUES (?, ?, ?)
    """, (
        "Expired test question",
        "Expired answer",
        expired_time
    ))

    connection.commit()

    # Check valid entry
    cursor.execute("""
        SELECT answer FROM cache
        WHERE question = ?
        AND datetime(expires_at) > datetime('now', 'localtime')
    """, ("How can I track my order?",))

    print("Valid entry:", "HIT" if cursor.fetchone() else "MISS")

    # Check expired entry
    cursor.execute("""
        SELECT answer FROM cache
        WHERE question = ?
        AND datetime(expires_at) > datetime('now', 'localtime')
    """, ("Expired test question",))

    print("Expired entry:", "HIT" if cursor.fetchone() else "MISS")

    # Delete expired entries
    cursor.execute("""
        DELETE FROM cache
        WHERE datetime(expires_at) <= datetime('now', 'localtime')
    """)

    connection.commit()

    cursor.execute("SELECT COUNT(*) FROM cache")
    print("Entries remaining:", cursor.fetchone()[0])

    connection.close()

finally:
    if os.path.exists(db_path):
        os.remove(db_path)
