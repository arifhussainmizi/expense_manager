from fastapi import FastAPI
from database import engine,Base
from controller.expense_controller import router


app = FastAPI()
Base.metadata.create_all(engine)
app.include_router(router)
