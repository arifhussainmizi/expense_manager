from fastapi import APIRouter, status
from schema import Create_expense,expense_response,Expense_Update
from service.expense_service import ExpenseService

router = APIRouter(prefix="/expense",tags=["expense"])


@router.post("/expense")
def create_expense(expense:Create_expense):
    service=ExpenseService()
    return service.save_expense(expense)

@router.get("/all_expense")
def get_expense():
    service=ExpenseService()
    return service.get_all_expense()

@router.post("/{id}/",status_code=status.HTTP_201_CREATED)
def update_expense(id:int, expense_payload: Expense_Update):
    service=ExpenseService()
    return service.update_expense(id,expense_payload)

@router.get("/max_expense",status_code=status.HTTP_200_OK)
def max_expense():
    service=ExpenseService()
    return service.get_maximum_expense()

@router.get("/sum_of_expense",status_code=status.HTTP_200_OK)
def get_sum_of_expense():
    service=ExpenseService()
    return service.get_sum_of_expense()









