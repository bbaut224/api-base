from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# URL подключения к SQLite
# ./test.db — файл создастся автоматически
DATABASE_URL = "sqlite:///./test.db"

# create_engine — объект, представляющий подключение к базе
# check_same_thread=False — обязательный параметр для SQLite в многопоточном FastAPI
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# sessionmaker создаёт фабрику SQLAlchemy-сессий.
# Каждая сессия — объект для работы с БД внутри запроса FastAPI.
SessionLocal = sessionmaker(
    autocommit=False,  # Не коммитим автоматически, делаем вручную
    autoflush=False,   # Не пушим изменения сами — под контролем
    bind=engine,
)

# Базовый класс для моделей (ORM)
Base = declarative_base()
