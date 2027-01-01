from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field



class Create_expense(BaseModel):
    expense_description: str
    expense_amount: float=Field(gt=0)



class expense_response(BaseModel):
    id: int
    expense_description: str
    expense_amount: float
    expense_date: datetime

    class Config:
        from_attributes = True

class Expense_Update(BaseModel):
    expense_description: Optional[str]=None
    expense_amount: Optional[float]=None










