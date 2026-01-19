from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class Create_user(BaseModel):
    name: str
    email: str
    password: str
    role: str
    is_active: bool = True
    last_login: Optional[datetime] = None

    class Config:
        from_attributes = True


class Update_user(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
    last_login: Optional[datetime] = None


