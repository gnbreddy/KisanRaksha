from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db, engine, Base
import models

# Magic line: Creates all tables automatically
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "KisanRaksha Backend is Online 🚀"}

@app.get("/db-check")
def test_db(db: Session = Depends(get_db)):
    try:
        db.execute(text("INSERT INTO users (phone_number, full_name) VALUES ('9999999999', 'Test Farmer') ON CONFLICT DO NOTHING"))
        db.commit()
        return {"status": "Success", "message": "Connected to Postgres & wrote data!"}
    except Exception as e:
        return {"status": "Error", "detail": str(e)}