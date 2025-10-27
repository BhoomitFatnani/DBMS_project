import sqlite3

def init_db():
    conn = sqlite3.connect("hostel.db")
    cur = conn.cursor()

    # Room table
    cur.execute('''
        CREATE TABLE IF NOT EXISTS Room (
            room_id INTEGER PRIMARY KEY AUTOINCREMENT,
            room_no TEXT NOT NULL UNIQUE,
            capacity INTEGER NOT NULL,
            occupants INTEGER DEFAULT 0
        )
    ''')

    # Student table
    cur.execute('''
        CREATE TABLE IF NOT EXISTS Student (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            room_no TEXT NOT NULL,
            phone TEXT NOT NULL,
            admission_date TEXT NOT NULL,
            fees_paid REAL NOT NULL,
            FOREIGN KEY (room_no) REFERENCES Room(room_no)
        )
    ''')

    conn.commit()
    conn.close()