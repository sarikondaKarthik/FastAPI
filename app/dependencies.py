from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.user import User
from app.services.token import verify_access_token

oauth_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token:str = Depends(oauth_scheme) , db:Session = Depends(get_db)):
    user_id = verify_access_token(token)
    if user_id is None:
       raise HTTPException(
         status_code=status.HTTP_401_UNAUTHORIZED ,
         detail="Invalid or expired token"
       )

    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User accuont is inactive"
        )
    return user

def require_role(required_role : str):

    def role_checker( current_user: User = Depends(get_current_user)):

         if current_user.role != required_role :
            raise HTTPException(
                status_code=403 ,
                detail="You don't have permission to access this resource"
            )

         return current_user
    return role_checker