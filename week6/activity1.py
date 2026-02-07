class StudentRecords:
    def __init__(self):
        # Dictionary: student_id -> student_name
        self.students = {
            101: "Ram",
            102: "Amit",
            103: "Ravi",
            104: "Hari",
            105: "Priya"
        }

        # Dictionary: student_id -> MSE800 score
        self.scores = {
            101: 78,
            102: 45,
            103: 62,
            104: 88,
            105: 49
        }

    def get_passed_students(self):
        passed_students = {}

        for student_id, score in self.scores.items():
            if score >= 50:
                passed_students[student_id] = {
                    "Name": self.students[student_id],
                    "Score": score
                }

        return passed_students


# Main Program
record = StudentRecords()

print("Passed Students (Score ≥ 50%):")
passed = record.get_passed_students()

for sid, details in passed.items():
    print(f"ID: {sid}, Name: {details['Name']}, Score: {details['Score']}")
