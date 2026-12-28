from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from urllib.parse import quote_plus

# SQL Server connection
connection_string = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=FastAPI_CRUD;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

connection_url = quote_plus(connection_string)

DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={connection_url}"

# Create engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# Create database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for models
Base = declarative_base()


# Database dependency
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()