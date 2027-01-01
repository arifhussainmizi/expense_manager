from database import engine,SessionLocal
from model.expense_model import ExpenseModel
from sqlalchemy import func


class ExpenseRepository():
    def __init__(self):
        self.conn = SessionLocal()

    def addExpense(self, expense: ExpenseModel):
        self.conn.add(expense)
        self.conn.flush()
        self.conn.commit()
        self.conn.refresh(expense)
        return expense
    def get_all_expense(self):
        return self.conn.query(ExpenseModel).all()

    def update_expense(self, id:int, expense_payload: dict):
        expense = self.conn.query(ExpenseModel).filter(ExpenseModel.id == id).first()
        for key, value in expense_payload.items():
            setattr(expense, key, value)
        self.conn.commit()
        self.conn.refresh(expense)
        return expense

    def get_maximum_expense(self):
        return self.conn.query(ExpenseModel).order_by(ExpenseModel.expense_amount.desc()).first()

    def get_sum_of_expense(self):
        total_expense=self.conn.query(func.sum(ExpenseModel.expense_amount)).scalar()
        return float(total_expense) if total_expense is not None else 0.0


