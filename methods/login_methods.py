from sqlalchemy.orm import Session
from fastapi import HTTPException
from methods.auth_methods import verify_password, create_access_token
from modals.individual_user import IndividualUser
from modals.business_user import BusinessUser
from datetime import timedelta

ACCESS_TOKEN_EXPIRE_MINUTES = 60

def authenticate_user(db: Session, email: str, password: str):
    # Try individual users
    user = db.query(IndividualUser).filter(IndividualUser.email == email).first()
    account_type = "individual" if user else None

    # If not found, try business
    if not user:
        user = db.query(BusinessUser).filter(BusinessUser.email == email).first()
        account_type = "business" if user else None

    if not user or not verify_password(password, user.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    # Issue JWT token
    access_token = create_access_token(
        data={"sub": str(user.id), "account_type": account_type},
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "account_type": account_type
    }