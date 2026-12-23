import attendance


def setup_function():
    attendance.students.clear()
    attendance.attendance.clear()


def test_add_student():
    result = attendance.add_student(1, "Ahmed")
    assert result == "Student added successfully"


def test_duplicate_student():
    attendance.add_student(1, "Ahmed")
    result = attendance.add_student(1, "Sara")
    assert result == "Student already exists"


def test_mark_present():
    attendance.add_student(1, "Ahmed")
    result = attendance.mark_attendance(1, "Present")
    assert result == "Attendance recorded successfully"


def test_invalid_status():
    attendance.add_student(1, "Ahmed")
    result = attendance.mark_attendance(1, "Late")
    assert result == "Invalid status"


def test_attendance_percentage():
    attendance.add_student(1, "Ahmed")
    attendance.add_student(2, "Sara")

    attendance.mark_attendance(1, "Present")
    attendance.mark_attendance(2, "Absent")

    assert attendance.attendance_percentage() == 50
