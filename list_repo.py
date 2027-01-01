from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import create_engine, String, Text, select, ForeignKey, Integer, update, delete, inspect
from sqlalchemy.orm import DeclarativeBase, Session, mapped_column, Mapped, relationship
from listclasses2 import Base

def add_item(session: Session, table: Base, **kwargs):
    new_book = table(**kwargs)
    session.add(new_book)
    session.commit()

def get_items(session: Session, table: Base):
    stmt = select(table.__table__)
    items = session.execute(stmt).tuples().all()
    return items

def delete_item(session : Session, table : Base, name: str, primary_key : str):
    stmt = (delete(table)
            .where(getattr(table, primary_key) == name))
    session.execute(stmt)
    session.commit()

def edit_item(session : Session, table : Base, name : str, primary_key : str, **kwargs):
    stmt = (update(table)
            .where(getattr(table, primary_key) == name)
            .values(**kwargs))
    session.execute(stmt)
    session.commit()

def get_columns(table : Base):
    mapper = inspect(table)
    columns = list((mapper.columns.keys()))
    return columns
