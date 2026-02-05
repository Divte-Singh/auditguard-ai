from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base
from app.db.database import engine

Base = declarative_base()

class Employee(Base):
    __tablename__ = "employees"
    employee_id = Column(String, primary_key=True)
    name = Column(String)
    department = Column(String)
    trust_score = Column(Integer)

class Expense(Base):
    __tablename__ = "expenses"
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String)
    amount = Column(Float)
    merchant = Column(String)
    category = Column(String)
    description = Column(String)
    expense_date = Column(DateTime)
    risk_score = Column(Integer)
    flags = Column(String)
    is_auto_approved = Column(Integer)

Base.metadata.create_all(bind=engine)
