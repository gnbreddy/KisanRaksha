from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# ⚠️ UPDATE THIS PASSWORD if it's different!
# Format: postgresql://user:password@localhost/dbname
SQLALCHEMY_DATABASE_URL = "postgresql://kisan_admin:2004@localhost/kisanraksha"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to use in other files
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()