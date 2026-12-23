students = {}


def add_student(student_id, name):
    if student_id in students:
        return "Student already exists"

    students[student_id] = name
    return "Student added successfully"


def mark_attendance(student_id, status):
    if student_id not in students:
        return "Student not found"

    if status not in ["Present", "Absent"]:
        return "Invalid status"

    attendance[student_id] = status
    return "Attendance recorded successfully"


def get_attendance():
    return attendance


def attendance_percentage():
    if not attendance:
        return 0

    present = sum(
        1 for status in attendance.values()
        if status == "Present"
    )

    return (present / len(attendance)) * 100


attendance = {}


if __name__ == "__main__":
    add_student(1, "Ahmed")
    add_student(2, "Sara")

    mark_attendance(1, "Present")
    mark_attendance(2, "Absent")

    print("Students:", students)
    print("Attendance:", get_attendance())
    print("Attendance Percentage:", attendance_percentage())
