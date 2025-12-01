from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
from database import engine
import schemas, crud
from auth import (
    get_db, verify_password,
    create_access_token, get_current_user
)

# Создаём таблицы, если их нет
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

#Пример работы с JWT (Если нужно)
# --- Регистрация ---
# @app.post("/register", response_model=schemas.User)
# def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
#     # Проверяем, существует ли email
#     if crud.get_user_by_email(db, user.email):
#         raise HTTPException(status_code=400, detail="Email already exists")

#     # Создаём и возвращаем пользователя
#     return crud.create_user(db, user)

# --- Логин ---
# @app.post("/login", response_model=schemas.Token)
# def login(credentials: schemas.UserCreate, db: Session = Depends(get_db)):
#     """
#     Логин принимает email+password.
#     Проверяет пользователя, выдаёт JWT.
#     """
#     db_user = crud.get_user_by_email(db, credentials.email)

#     if not db_user:
#         raise HTTPException(status_code=401, detail="Invalid credentials")

#     # Проверяем пароль
#     if not verify_password(credentials.password, db_user.password_hash):
#         raise HTTPException(status_code=401, detail="Invalid credentials")

#     # Генерируем токен
#     token = create_access_token({"sub": str(db_user.id)})

#     return {"access_token": token, "token_type": "bearer"}

# # --- Защищённый endpoint ---
# @app.get("/me", response_model=schemas.User)
# def get_me(current_user = Depends(get_current_user)):
#     """
#     Этот роут доступен только если в заголовке есть Bearer <token>.
#     Возвращает текущего пользователя.
#     """
#     return current_user
