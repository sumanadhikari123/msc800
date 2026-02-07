import sqlite3

class StudentDatabase:
    def __init__(self, db_name="students.db"):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS Student (
                student_id INTEGER PRIMARY KEY,
                student_name TEXT NOT NULL,
                score INTEGER NOT NULL
            )
        """)
        self.connection.commit()

    def insert_students(self):
        students_data = [
            (101, "Jhon", 78),
            (102, "Amit", 45),
            (103, "Ravi", 62),
            (104, "Amy", 88),
            (105, "Priya", 49)
        ]

        self.cursor.executemany("""
            INSERT OR REPLACE INTO Student (student_id, student_name, score)
            VALUES (?, ?, ?)
        """, students_data)

        self.connection.commit()

    def get_top_three_students(self):
        self.cursor.execute("""
            SELECT student_id, student_name, score
            FROM Student
            ORDER BY score DESC
            LIMIT 3
        """)
        return self.cursor.fetchall()

    def close_connection(self):
        self.connection.close()


# Main Program
db = StudentDatabase()
db.insert_students()

print("Top 3 Students Based on Score:")
top_students = db.get_top_three_students()

for student in top_students:
    print(f"ID: {student[0]}, Name: {student[1]}, Score: {student[2]}")

db.close_connection()
