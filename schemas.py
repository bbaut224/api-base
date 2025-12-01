from pydantic import BaseModel


#Ваши схемы здесь
#Пример:
# ===== USER SCHEMAS =====

# class UserBase(BaseModel):
#     name: str
#     email: str

# class UserCreate(UserBase):
#     password: str

# class User(UserBase):
#     id: int

#     class Config:
#         orm_mode = True


# class Token(BaseModel):
#     access_token: str
#     token_type: str = "bearer"


# # ===== POST SCHEMAS =====

# class PostBase(BaseModel):
#     title: str
#     content: str

# class PostCreate(PostBase):
#     pass

# class Post(PostBase):
#     id: int
#     owner_id: int

#     class Config:
#         orm_mode = True
