from sqlalchemy.orm import Session
from modals.business_user import BusinessUser
from methods.auth_methods import hash_password

def create_business_user(db: Session, company_name, company_reg, registered_address, director_name, director_contact, business_bank_details, email, password):
    hashed_pw = hash_password(password)
    new_user = BusinessUser(
        company_name=company_name,
        company_reg=company_reg,
        registered_address=registered_address,
        director_name=director_name,
        director_contact=director_contact,
        business_bank_details=business_bank_details,
        email=email,
        password=hashed_pw
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_business_by_email(db: Session, email: str):
    return db.query(BusinessUser).filter(BusinessUser.email == email).first()

def list_businesses(db: Session):
    return db.query(BusinessUser).all()

def delete_business(db: Session, user_id: int):
    user = db.query(BusinessUser).filter(BusinessUser.id == user_id).first()
    if user:
        db.delete(user)
        db.commit()
    return user