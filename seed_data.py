from app.database import SessionLocal, init_db
from app.models.classroom import Classroom
from app.models.student import Student


def seed():
    init_db()
    db = SessionLocal()

    try:
        if db.query(Classroom).count() > 0:
            print("Du lieu mau da ton tai, bo qua qua trinh seed")
            return

        classrooms = [
            Classroom(class_code="IT01", class_name="Cong nghe thong tin 1", max_students=3, status="active"),
            Classroom(class_code="IT02", class_name="Cong nghe thong tin 2", max_students=2, status="active"),
            Classroom(class_code="IT03", class_name="Cong nghe thong tin 3", max_students=5, status="inactive"),
        ]
        db.add_all(classrooms)
        db.commit()
        for c in classrooms:
            db.refresh(c)

        students = [
            Student(student_code="SV001", full_name="Nguyen Van A", email="a@example.com", age=20, gender="male", class_id=classrooms[0].id),
            Student(student_code="SV002", full_name="Tran Thi B", email="b@example.com", age=21, gender="female", class_id=classrooms[0].id),
        ]
        db.add_all(students)
        db.commit()

        print("Da tao du lieu mau thanh cong")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
