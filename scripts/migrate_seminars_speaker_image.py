import sqlite3
import os

def migrate():
    db_path = os.path.join(os.path.dirname(__file__), '../db/glimprint.db')
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    try:
        print("Checking for speaker_image_data column...")
        cursor.execute("PRAGMA table_info(seminars)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'speaker_image_data' not in columns:
            print("Adding speaker_image_data column...")
            cursor.execute("ALTER TABLE seminars ADD COLUMN speaker_image_data BLOB")
        else:
            print("speaker_image_data column already exists.")

        if 'speaker_image_mime' not in columns:
            print("Adding speaker_image_mime column...")
            cursor.execute("ALTER TABLE seminars ADD COLUMN speaker_image_mime TEXT")
        else:
            print("speaker_image_mime column already exists.")

        conn.commit()
        print("Migration successful.")
    except Exception as e:
        print(f"Migration failed: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate()
