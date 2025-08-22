from sqlalchemy.orm import Session
from app.models.Users.UsersModel import Users, RoleEnum
from app.schemas.Users.UserSchemas import UserCreate, UserUpdate
from passlib.hash import bcrypt
from fastapi import HTTPException, status


def createUser(db: Session, user: UserCreate):
    # Verificar si el email ya existe
    db_user = db.query(Users).filter(Users.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    db_user = Users(
        nombre=user.nombre,
        email=user.email,
        password_hash=bcrypt.hash(user.password),
        rol=RoleEnum.user  # o user.rol si viene en el esquema
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def getUserById(db: Session, user_id: int):
    user = db.query(Users).filter(Users.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


def getAllUsers(db: Session):
    return db.query(Users).all()


def deleteUser(db: Session, user_id: int):
    user = getUserById(db, user_id)
    db.delete(user)
    db.commit()
    return {"detail": "User deleted successfully"}


def updateUser(db: Session, user_id: int, user_update: UserUpdate):
    user = getUserById(db, user_id)
    
    # Actualizar campos si vienen en el esquema (exclude_unset ignora los que no se envían)
    update_data = user_update.dict(exclude_unset=True)

    # Si actualizan password, hay que hashearla
    if "password" in update_data:
        update_data["password_hash"] = bcrypt.hash(update_data.pop("password"))

    for key, value in update_data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user
