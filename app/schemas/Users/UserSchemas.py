from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    nombre: str
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    nombre: str
    email: str
    rol: str
    class Config:
        orm_mode = True


class UserUpdate(BaseModel):
    nombre: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None  # Si quieres permitir actualizar la contraseña

    class Config:
        orm_mode = True
