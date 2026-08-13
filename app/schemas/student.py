from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.schemas.classroom import ClassroomNested

Gender = Literal["male", "female", "other"]


class StudentCreate(BaseModel):
    student_code: str = Field(..., min_length=3, max_length=20)
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    age: int = Field(..., ge=16, le=60)
    gender: Gender
    class_id: int = Field(..., ge=1)


class StudentUpdate(BaseModel):
    student_code: Optional[str] = Field(None, min_length=3, max_length=20)
    full_name: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, ge=16, le=60)
    gender: Optional[Gender] = None
    class_id: Optional[int] = Field(None, ge=1)


class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    student_code: str
    full_name: str
    email: str
    age: int
    gender: str
    classroom: Optional[ClassroomNested] = None
