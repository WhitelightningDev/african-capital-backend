from sqlalchemy.orm import Session
from modals.individual_user import IndividualUser
from methods.auth_methods import hash_password

def create_individual_user(db: Session, first_name, surname, id_number, address, phone, email, bank_details, password):
    hashed_pw = hash_password(password)
    new_user = IndividualUser(
        first_name=first_name,
        surname=surname,
        id_number=id_number,
        address=address,
        phone=phone,
        email=email,
        bank_details=bank_details,
        password=hashed_pw
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_individual_by_email(db: Session, email: str):
    return db.query(IndividualUser).filter(IndividualUser.email == email).first()

def list_individuals(db: Session):
    return db.query(IndividualUser).all()

def delete_individual(db: Session, user_id: int):
    user = db.query(IndividualUser).filter(IndividualUser.id == user_id).first()
    if user:
        db.delete(user)
        db.commit()
    return user