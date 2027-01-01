from datetime import datetime

from sqlalchemy import String, Column, Integer, DateTime, Float, ForeignKey
from database import Base

class ExpenseModel(Base):
    __tablename__ = 'expense'
    id = Column(Integer, primary_key=True, autoincrement=True)
    expense_description = Column(String(100), nullable=False)
    expense_amount = Column(Float, nullable=False)
    expense_date = Column(DateTime, default=datetime.now(), nullable=False)
