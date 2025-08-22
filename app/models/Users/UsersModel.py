from sqlalchemy import Column, Integer, String, Enum, ForeignKey, Date, Time, JSON, DateTime, Float
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime, timezone
import enum



class RoleEnum(enum.Enum):
    user = "user"
    admin = "admin"


class Users(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    email = Column(String(100), unique=True, index=True)
    password_hash = Column(String(255))
    rol = Column(Enum(RoleEnum), default=RoleEnum.user)
    # multas = Column(Integer, default=0)  # Ya no es necesario si usamos tabla
   # penalties = relationship("Penalty", back_populates="usuario")
   # reservas = relationship("Reservation", back_populates="usuario")