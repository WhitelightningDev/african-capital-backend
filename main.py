from fastapi import FastAPI
from routes import login, register

app = FastAPI()

# Authentication routes
app.include_router(register.router, prefix="/auth", tags=["Auth"])
app.include_router(login.router, prefix="/auth", tags=["Auth"])