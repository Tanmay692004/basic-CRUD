from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional 

class User(BaseModel):
    name: str
    email: EmailStr
    age: int
    is_active : bool = True
    bio: Optional[str] = "no bio"