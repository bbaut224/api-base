from sqlalchemy.orm import Session
import models, schemas
from auth import hash_password


# Ваши запросы к базе данных здесь
# Пример:
# ----- USERS -----

#получени юзера по email
# def get_user_by_email(db: Session, email: str):
#     return db.query(models.User).filter(models.User.email == email).first()

#Создание юзера
# def create_user(db: Session, user: schemas.UserCreate):
#     db_user = models.User(
#         name=user.name,
#         email=user.email,
#         password_hash=hash_password(user.password),
#     )
#     db.add(db_user)
#     db.commit()
#     db.refresh(db_user)
#     return db_user


# # ----- POSTS -----

# def create_post(db: Session, post: schemas.PostCreate, user_id: int):
#     db_post = models.Post(
#         title=post.title,
#         content=post.content,
#         owner_id=user_id
#     )
#     db.add(db_post)
#     db.commit()
#     db.refresh(db_post)
#     return db_post


# def get_user_posts(db: Session, user_id: int):
#     """Получить только посты текущего пользователя"""
#     return db.query(models.Post).filter(models.Post.owner_id == user_id).all()
