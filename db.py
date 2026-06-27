import sqlite3

class DB:
    def __init__(self):
        self.conn = sqlite3.connect("students.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            roll TEXT UNIQUE,
            course TEXT,
            marks REAL
        )
        """)
        self.conn.commit()

    def add_student(self, name, roll, course, marks):
        try:
            self.cursor.execute("""
            INSERT INTO students (name, roll, course, marks)
            VALUES (?, ?, ?, ?)
            """, (name, roll, course, marks))
            self.conn.commit()
            return "Added"
        except:
            return "Roll exists"

    def get_all(self):
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()

    def delete(self, roll):
        self.cursor.execute("DELETE FROM students WHERE roll=?", (roll,))
        self.conn.commit()

    def update(self, roll, name, course, marks):
        self.cursor.execute("""
        UPDATE students
        SET name=?, course=?, marks=?
        WHERE roll=?
        """, (name, course, marks, roll))
        self.conn.commit()

    def search(self, roll):
        self.cursor.execute("SELECT * FROM students WHERE roll=?", (roll,))
        return self.cursor.fetchone()