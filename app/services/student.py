from typing import Optional

from sqlalchemy import func, or_
from sqlalchemy.orm import Session, joinedload

from app.exceptions import BusinessException, ConflictException, NotFoundException
from app.models.classroom import Classroom
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentUpdate


def get_students(
    db: Session,
    search: Optional[str] = None,
    class_id: Optional[int] = None,
):
    query = db.query(Student).options(joinedload(Student.classroom))

    if search:
        keyword = f"%{search}%"
        query = query.filter(
            or_(
                Student.full_name.ilike(keyword),
                Student.student_code.ilike(keyword),
                Student.email.ilike(keyword),
            )
        )

    if class_id is not None:
        query = query.filter(Student.class_id == class_id)

    return query.order_by(Student.id).all()


def get_student_by_id(db: Session, student_id: int) -> Student:
    student = (
        db.query(Student)
        .options(joinedload(Student.classroom))
        .filter(Student.id == student_id)
        .first()
    )
    if not student:
        raise NotFoundException(f"Khong tim thay sinh vien co id {student_id}")
    return student


def _get_active_classroom_with_capacity(db: Session, class_id: int) -> Classroom:
    classroom = db.query(Classroom).filter(Classroom.id == class_id).first()
    if not classroom:
        raise NotFoundException(f"Khong tim thay lop hoc co id {class_id}")

    if classroom.status != "active":
        raise BusinessException(f"Lop hoc {classroom.class_code} khong con hoat dong")

    current_count = (
        db.query(func.count(Student.id))
        .filter(Student.class_id == class_id)
        .scalar()
    )
    if current_count >= classroom.max_students:
        raise BusinessException(f"Lop hoc {classroom.class_code} da du so luong sinh vien")

    return classroom


def _check_student_code_unique(
    db: Session, student_code: str, exclude_student_id: Optional[int] = None
):
    query = db.query(Student).filter(Student.student_code == student_code)
    if exclude_student_id is not None:
        query = query.filter(Student.id != exclude_student_id)
    if query.first():
        raise ConflictException(f"Ma sinh vien {student_code} da ton tai")


def _check_email_unique(
    db: Session, email: str, exclude_student_id: Optional[int] = None
):
    query = db.query(Student).filter(Student.email == email)
    if exclude_student_id is not None:
        query = query.filter(Student.id != exclude_student_id)
    if query.first():
        raise ConflictException(f"Email {email} da ton tai")


def create_student(db: Session, payload: StudentCreate) -> Student:
    _get_active_classroom_with_capacity(db, payload.class_id)
    _check_student_code_unique(db, payload.student_code)
    _check_email_unique(db, payload.email)

    student = Student(
        student_code=payload.student_code,
        full_name=payload.full_name,
        email=payload.email,
        age=payload.age,
        gender=payload.gender,
        class_id=payload.class_id,
    )
    db.add(student)
    db.commit()
    db.refresh(student)
    return get_student_by_id(db, student.id)


def update_student(db: Session, student_id: int, payload: StudentUpdate) -> Student:
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise NotFoundException(f"Khong tim thay sinh vien co id {student_id}")

    update_data = payload.model_dump(exclude_unset=True)

    if "student_code" in update_data:
        _check_student_code_unique(db, update_data["student_code"], student_id)

    if "email" in update_data:
        _check_email_unique(db, update_data["email"], student_id)

    if "class_id" in update_data and update_data["class_id"] != student.class_id:
        _get_active_classroom_with_capacity(db, update_data["class_id"])

    for field, value in update_data.items():
        setattr(student, field, value)

    db.commit()
    db.refresh(student)
    return get_student_by_id(db, student.id)
