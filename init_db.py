import sqlite3

def init_db():
    con = sqlite3.connect("error_log.db")
    c= con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS errors(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            category TEXT,
            content TEXT,
            fix TEXT,
            deleted INTEGER DEFAULT 0
        )
    ''')
    con.commit()
    con.close()

if __name__ == "__main__":
    init_db()