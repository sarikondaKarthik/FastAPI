from pydantic import BaseModel ,EmailStr, Field

#this is used to client request data 
class UserCreate(BaseModel):
    full_name: str = Field(min_length=3,max_length=15)
    email:EmailStr
    password:str =Field(min_length=8)

#this is used to API sends back to the client.
class UserResponse(BaseModel):
    id:int
    full_name:str
    email:EmailStr
    role:str
    is_active: bool


class UserLogin(BaseModel):
    email : EmailStr
    password : str


class Config:
    from_attributes = True

