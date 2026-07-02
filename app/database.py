from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from pathlib import Path
from urllib.parse import quote_plus
import os

env_path = Path(__file__).resolve().parent.parent / ".env"
print(env_path)   # Temporary, just for debugging
load_dotenv(env_path)
password = quote_plus(os.getenv("DB_PASSWORD"))
DATABASE_URL = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:{password}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
try:
    with engine.connect() as connection:
        print("Database Connected Successfully!")
except Exception as e:
    print("Connection Error:", e)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()