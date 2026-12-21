import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL, make_url
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()


def get_database_url() -> URL:
    database_url = os.getenv("DATABASE_URL", "").strip()

    # Cloud PostgreSQL configuration
    if database_url:
        url = make_url(database_url)

        if url.drivername in (
            "postgres",
            "postgresql",
            "postgresql+psycopg",
        ):
            return url.set(drivername="postgresql+psycopg")

        raise ValueError("DATABASE_URL must use a supported PostgreSQL URL.")

    # Local MySQL configuration
    return URL.create(
        drivername="mysql+pymysql",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME", "resolveai"),
    )


DATABASE_URL = get_database_url()

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=300,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
