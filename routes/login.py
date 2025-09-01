from fastapi import APIRouter, Depends
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from database import get_db
from methods.login_methods import authenticate_user

router = APIRouter()

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

@router.post("/login")
def login_user(request: LoginRequest, db: Session = Depends(get_db)):
    return authenticate_user(db, request.email, request.password)