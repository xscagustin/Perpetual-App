from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import create_engine, String, Text, select, ForeignKey, Integer
from sqlalchemy.orm import DeclarativeBase, Session, mapped_column, Mapped, relationship

class Base(DeclarativeBase):
    pass

class Book(Base):
    __tablename__ = "ReadingList"

    name: Mapped[str] = mapped_column(Text, primary_key=True)
    author: Mapped[str] = mapped_column(String(30), default="Unknown Author")
    current_page: Mapped[int] = mapped_column()
    total_pages: Mapped[int] = mapped_column()
    file_type: Mapped[str] = mapped_column(String(4))
    status: Mapped[str] = mapped_column(String(11))

    def __repr__(self):
        return f"Book(id={self.name}, name={self.author})"

# class Task(Base):
#     __tablename__ = "TaskList"

#     id: Mapped[int] = mapped_column(primary_key=True)
#     to_do: Mapped[str] = mapped_column(Text)
#     type: Mapped[str] = String(String(7)) # Personal, School, Work
#     status: Mapped[int] = mapped_column() # Not Started, In Progress, Completed
#     subtask_id: Mapped[int] = mapped_column()

