from sqlalchemy.orm import Session
from pwdlib import PasswordHash
from app.models.user import User

password_hash = PasswordHash.recommended()

def register_user(db: Session, user_data):

    # Check whether the email already exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()

    if existing_user:
        return None

    # Hash the password
    hashed_password = password_hash.hash(user_data.password)

    # Create a new user   
    new_user = User(
        full_name = user_data.full_name,
        email = user_data.email ,
        hashed_password=hashed_password
    )

    # Save user to database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
    
def hash_password(plain_password: str) -> str:
    return password_hash.hash(plain_password)


def verify_password(plain_password: str, hashed_password:str) -> bool:
    return password_hash.verify(
        plain_password ,
        hashed_password
    )


def authenticate_user(db :Session , email: str, password: str):
    user = db.query(User).filter(User.email == email).first()

    if not user:
        return None

    if not verify_password(password, user.hashed_password):
        return None

    if not user.is_active:
        return None

    return user