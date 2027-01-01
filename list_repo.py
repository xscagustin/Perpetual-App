from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import create_engine, String, Text, select, ForeignKey, Integer, update, delete, inspect
from sqlalchemy.orm import DeclarativeBase, Session, mapped_column, Mapped, relationship
from listclasses2 import Base

def add_item(session, table: Base, name : str, author : str, current_page : int, 
             total_pages : int, file_type : str, status : str):
    new_book = table(name=name, author=author, current_page=current_page, 
                     total_pages=total_pages, file_type=file_type, status=status)
    session.add(new_book)
    session.commit()

def get_items(session: Session, table: Base):
    stmt = select(table.__table__)
    items = session.execute(stmt).tuples().all()
    return items

def delete_item(session : Session, table : Base, name: str):
    stmt = (delete(table)
            .where(table.name == name))
    session.execute(stmt)
    session.commit()

def edit_item(session : Session, table : Base, name : str, cpage : int, tpage : int, status : str):
    stmt = (update(table)
            .where(table.name == name)
            .values(current_page=cpage, total_pages=tpage, status=status)
        )
    session.execute(stmt)
    session.commit()

def get_columns(table : Base):
    mapper = inspect(table)
    columns = list((mapper.columns.keys()))
    return columns
