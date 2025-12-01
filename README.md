
---

# 🚀 FastAPI — Быстрый старт (памятка)

Эта памятка поможет быстро развернуть и начать работу с проектом на FastAPI: создать окружение, установить зависимости, реализовать модели/схемы/CRUD и запустить сервер.

---

## 1. 📥 Склонировать / скачать репозиторий

```bash
git clone https://github.com/bbaut224/api-base
cd api-base
```

Или скачайте ZIP и распакуйте.

---

## 2. 🏗 Создать проект и виртуальное окружение

### PyCharm

1. Создайте новый пустой проект.
2. Скопируйте файлы из репозитория в корень проекта.
3. Настройте интерпретатор проекта на виртуальное окружение (Settings → Project Interpreter).

### VS Code / терминал

Создать виртуальное окружение:

```bash
python -m venv env
```

Создайте новый терминал (сверху Terminal -> New Terminal)

---

## 3. 📦 Установить зависимости

В корне проекта должен быть файл `req.txt` (или `requirements.txt`).

Команда:

```bash
pip install -r req.txt
```

---

## 4. 🧱 Реализовать модели в `models.py`

Модели описывают таблицы БД через SQLAlchemy. Пример минимальной модели:

```python
# app/models.py
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)

    posts = relationship("Post", back_populates="owner")

class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="posts")
```

> После изменения моделей можно (на dev) вызывать:
>
> ```py
> models.Base.metadata.create_all(bind=engine)
> ```
>
> чтобы создать таблицы в SQLite.

---

## 5. 🧾 Создать Pydantic-схемы в `schemas.py`

Схемы описывают формат входящих/исходящих данных. Обязательно `orm_mode = True` для возврата ORM-объектов.

```python
# app/schemas.py
from pydantic import BaseModel

class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int
    class Config:
        orm_mode = True

class PostBase(BaseModel):
    title: str
    content: str

class PostCreate(PostBase):
    pass

class PostOut(PostBase):
    id: int
    owner_id: int
    class Config:
        orm_mode = True
```

---

## 6. 🔧 Реализовать CRUD-логику в `crud.py`

В этом файле — функции для работы с БД (создать/читать/обновить/удалить). Пример:

```python
# app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(name=user.name, email=user.email, password_hash=hash_password(user.password))
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def create_post(db: Session, post: schemas.PostCreate, user_id: int):
    db_post = models.Post(title=post.title, content=post.content, owner_id=user_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

def get_posts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Post).offset(skip).limit(limit).all()
```

(Добавьте `hash_password`/верификацию отдельно в `auth.py`, если нужно.)

---

## 7. 🌐 Реализовать эндпоинты в `main.py`

Минимальные GET и POST:

```python
# app/main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import get_db
from . import crud, schemas

app = FastAPI()

@app.post("/users", response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

@app.get("/users/{user_id}", response_model=schemas.UserOut)
def read_user(user_id: int, db: Session = Depends(get_db)):
    u = crud.get_user(db, user_id)
    if not u:
        raise HTTPException(status_code=404, detail="User not found")
    return u

@app.get("/posts", response_model=list[schemas.PostOut])
def list_posts(db: Session = Depends(get_db)):
    return crud.get_posts(db)

@app.post("/posts", response_model=schemas.PostOut)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
    # временно: user_id = 1 (потом через auth)
    return crud.create_post(db, post, user_id=1)
```

---

## 8. 🔐 (Опционально) Регистрация и логин (JWT)

* `auth.py`:

  * хэширование паролей (`passlib`)
  * генерация JWT (`python-jose`)
  * `get_current_user` зависимость

Пример команд/пакетов для JWT:

```bash
pip install python-jose[cryptography] passlib[bcrypt]
```

Пример использования в main.py, скелет в auth.py

---

## 9. ▶ Запуск сервера

Запустите:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Пояснение:

* `main:app` — файл `main.py`, объект `app`
* `--reload` — автоматический перезапуск при изменениях (для разработки)

---

## 10. 📚 Проверить документацию

Откройте в браузере:

* Swagger UI: `http://localhost:8000/docs`

Там можно тестировать эндпоинты.

---

## Примеры команд по памяти

```bash
# клонировать
git clone https://github.com/bbaut224/api-base
cd api-base

# создать окружение
python -m venv env
source env/bin/activate        # Linux/macOS
.\env\Scripts\activate         # Windows

# установить зависимости
pip install -r req.txt

# запустить
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

---

