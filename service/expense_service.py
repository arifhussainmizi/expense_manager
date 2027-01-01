from repository.expense_repository import ExpenseRepository
from model.expense_model import ExpenseModel
from schema import Create_expense, expense_response,Expense_Update

class ExpenseService():
    def __init__(self):
        self.expense_repository = ExpenseRepository()

    def save_expense(self, expense:Create_expense):
        model= ExpenseModel(**expense.model_dump())
        db_response=self.expense_repository.addExpense(model)
        return expense_response.model_validate(db_response)

    def get_all_expense(self):
        expense_list=self.expense_repository.get_all_expense()
        response_list=[]
        for expense in expense_list:
            response_list.append(expense_response.model_validate(expense))
        return response_list
    def update_expense(self,id:int, expense:Expense_Update):
        expense=expense.model_dump(exclude_unset=True,exclude_none=True)
        db_object=self.expense_repository.update_expense(id,expense)
        return expense_response.model_validate(db_object)


    def get_maximum_expense(self):
        expense=self.expense_repository.get_maximum_expense()
        return expense_response.model_validate(expense)

    def get_sum_of_expense(self):
        expense = self.expense_repository.get_sum_of_expense()
        return {"total_expense": expense}

