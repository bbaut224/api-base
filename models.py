from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# Пишите ваши модели здесь
# Пример:
# class User(Base):
#     __tablename__ = "users"

#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String, index=True)
#     email = Column(String, unique=True, index=True)
#     password_hash = Column(String)

#     # Связь: у пользователя много постов
#     posts = relationship("Post", back_populates="owner")


# class Post(Base):
#     __tablename__ = "posts"

#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String)
#     content = Column(String)

#     # Внешний ключ на таблицу users
#     owner_id = Column(Integer, ForeignKey("users.id"))

#     # Обратная связь
#     owner = relationship("User", back_populates="posts")
