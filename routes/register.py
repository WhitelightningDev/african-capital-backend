from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from database import get_db
from methods.individual_methods import create_individual_user, get_individual_by_email
from methods.business_methods import create_business_user, get_business_by_email

router = APIRouter()

class RegisterRequest(BaseModel):
    account_type: str  # "individual" or "business"
    email: EmailStr
    password: str

    # Individual fields
    first_name: str | None = None
    surname: str | None = None
    id_number: str | None = None
    address: str | None = None
    phone: str | None = None
    bank_details: str | None = None

    # Business fields
    company_name: str | None = None
    company_reg: str | None = None
    registered_address: str | None = None
    director_name: str | None = None
    director_contact: str | None = None
    business_bank_details: str | None = None

@router.post("/register")
def register_user(request: RegisterRequest, db: Session = Depends(get_db)):
    if request.account_type == "individual":
        existing_user = get_individual_by_email(db, request.email)
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")

        new_user = create_individual_user(
            db,
            first_name=request.first_name,
            surname=request.surname,
            id_number=request.id_number,
            address=request.address,
            phone=request.phone,
            email=request.email,
            bank_details=request.bank_details,
            password=request.password
        )
        return {"message": "Individual registered successfully", "user_id": new_user.id}

    elif request.account_type == "business":
        existing_user = get_business_by_email(db, request.email)
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")

        new_user = create_business_user(
            db,
            company_name=request.company_name,
            company_reg=request.company_reg,
            registered_address=request.registered_address,
            director_name=request.director_name,
            director_contact=request.director_contact,
            business_bank_details=request.business_bank_details,
            email=request.email,
            password=request.password
        )
        return {"message": "Business registered successfully", "user_id": new_user.id}

    else:
        raise HTTPException(status_code=400, detail="Invalid account type")