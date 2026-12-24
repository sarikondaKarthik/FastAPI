from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.user import UserCreate, UserResponse, UserLogin
from app.services.user import register_user, authenticate_user
from app.services.token import create_access_token
from app.dependencies import get_current_user
from app.models.user import User
from fastapi.security import OAuth2PasswordRequestForm
from app.dependencies import get_current_user, require_role


router=APIRouter(prefix="/auth",tags=["Authentication"])

@router.post("/register", response_model=UserResponse)
def register(user_data: UserCreate , db : Session = Depends(get_db)):
    new_user = register_user(db , user_data)

    if new_user is None:
        raise HTTPException(
            status_code=400 ,
            detail="Email already registerd"
        )
    return new_user



@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )
    access_token = create_access_token( data={"sub": str(user.id)})
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.get("/me",response_model=UserResponse)
def get_my_profile(current_user:User = Depends(get_current_user)):
    return current_user



@router.get("/admin")
def admin_dashboard( current_user : User = Depends(require_role("/admin"))):
     return {
        "message": "Welcome to Admin Dashboard",
        "user": current_user.full_name,
        "role": current_user.role
    }


@router.get("/agent")
def agent_dashboard(current_user: User = Depends(require_role("agent"))):
    return {
        "message": "Welcome to Agent Dashboard",
        "user": current_user.full_name,
        "role": current_user.role
    }

