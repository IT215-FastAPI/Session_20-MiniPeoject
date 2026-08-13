from typing import List

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Classroom(Base):
    __tablename__ = "classrooms"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    class_code: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    class_name: Mapped[str] = mapped_column(String(100), nullable=False)
    max_students: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="active")

    students: Mapped[List["Student"]] = relationship(
        back_populates="classroom", cascade="all, delete-orphan"
    )
