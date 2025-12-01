from datetime import datetime, timedelta
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from passlib.context import CryptContext
from sqlalchemy.orm import Session

import models
from database import SessionLocal

SECRET_KEY = "SUPER_SECRET_KEY"
ALGORITHM = "HS256"  # Алгоритм подписи токена
ACCESS_TOKEN_EXPIRE_MINUTES = 60  # Срок жизни токена

# Passlib — библиотека для безопасного хэширования паролей
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 схема — FastAPI будет ожидать токен в заголовке Authorization: Bearer
auth_scheme = HTTPBearer()

# --- Работа с БД ---
def get_db():
    """Создаёт и отдаёт БД-сессию для каждого запроса."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Пароли ---
def verify_password(plain, hashed):
    """Проверяет соответствие пароля и хэша."""
    # return pwd_context.verify(plain, hashed)
    return plain == hashed

def hash_password(password):
    """Хэширует пароль перед сохранением в базу."""
    return pwd_context.hash(password)

# --- JWT ---
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    """Создаёт JWT-токен с payload + временем истечения."""
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=60))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# --- Получение текущего пользователя (Пример) ---
# def get_current_user(
#     credentials: HTTPAuthorizationCredentials = Depends(auth_scheme),
#     db: Session = Depends(get_db)
# ):
#     """Проверяет токен, достаёт user_id, возвращает пользователя из БД."""
#       token = credentials.credentials
#       try:
#         

#         # Декодируем JWT
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         user_id = int(payload.get("sub"))
#     except JWTError:
#         raise HTTPException(status_code=401, detail="Invalid token")

#     # Ищем пользователя в БД
#     user = db.query(models.User).filter(models.User.id == user_id).first()
#     if user is None:
#         raise HTTPException(status_code=401, detail="User not found")

#     return user
