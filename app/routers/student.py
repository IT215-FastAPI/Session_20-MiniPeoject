from typing import Optional

from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.response_utils import build_response
from app.schemas.student import StudentCreate, StudentResponse, StudentUpdate
from app.services import student as student_service

router = APIRouter(prefix="/students", tags=["Students"])


@router.get("")
def list_students(
    request: Request,
    search: Optional[str] = Query(None, description="Tim theo ten, ma sinh vien hoac email"),
    class_id: Optional[int] = Query(None, description="Loc theo lop hoc"),
    db: Session = Depends(get_db),
):
    students = student_service.get_students(db, search=search, class_id=class_id)
    data = [StudentResponse.model_validate(s) for s in students]
    return build_response(
        request=request,
        status_code=200,
        message="Lay danh sach sinh vien thanh cong",
        data=data,
    )


@router.get("/{student_id}")
def get_student(request: Request, student_id: int, db: Session = Depends(get_db)):
    student = student_service.get_student_by_id(db, student_id)
    data = StudentResponse.model_validate(student)
    return build_response(
        request=request,
        status_code=200,
        message="Lay chi tiet sinh vien thanh cong",
        data=data,
    )


@router.post("")
def create_student(
    request: Request, payload: StudentCreate, db: Session = Depends(get_db)
):
    student = student_service.create_student(db, payload)
    data = StudentResponse.model_validate(student)
    return build_response(
        request=request,
        status_code=201,
        message="Them sinh vien thanh cong",
        data=data,
    )


@router.put("/{student_id}")
def update_student(
    request: Request,
    student_id: int,
    payload: StudentUpdate,
    db: Session = Depends(get_db),
):
    student = student_service.update_student(db, student_id, payload)
    data = StudentResponse.model_validate(student)
    return build_response(
        request=request,
        status_code=200,
        message="Cap nhat sinh vien thanh cong",
        data=data,
    )
