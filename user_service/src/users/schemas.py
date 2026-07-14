from pydantic import BaseModel, ConfigDict, EmailStr
from datetime import datetime




class UserCreateSchema(BaseModel):

    username : str

    email : EmailStr

    password : str

    model_config = ConfigDict(from_attributes=True)


class UserResponseSchema(BaseModel):

    id : int

    username : str

    email : EmailStr

    is_active : bool

    created_at : datetime

    model_config = ConfigDict(from_attributes=True)