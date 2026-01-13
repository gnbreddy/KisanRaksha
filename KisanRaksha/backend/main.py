from fastapi import FastAPI, Depends, HTTPException, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import numpy as np
from PIL import Image
import io

app = FastAPI(title="KisanRaksha API")

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- DATABASE CONFIG ---
# Replace 'password' with your actual Postgres password
DATABASE_URL = "postgresql://postgres:password@localhost:5432/kisanraksha"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- ROUTES ---

@app.get("/")
def health_check():
    return {"status": "online", "system": "KisanRaksha Backend"}

@app.get("/test-db")
def test_db_connection(db=Depends(get_db)):
    try:
        # Try a simple query
        db.execute(text("SELECT 1"))
        return {"status": "success", "message": "Database connected!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")

@app.post("/predict/disease")
async def predict_disease(file: UploadFile = File(...)):
    # Read and preprocess image
    image_data = await file.read()
    image = Image.open(io.BytesIO(image_data))
    image = image.resize((256, 256))
    
    # Mock prediction for now (replace with actual AI model later)
    predicted_class = "Healthy"
    confidence = 0.95
    
    return {
        "disease": predicted_class,
        "confidence": confidence,
        "cure": get_cure_info(predicted_class)
    }

def get_cure_info(disease_name):
    cures = {
        "Early Blight": "Use fungicides like Mancozeb. Rotate crops next season.",
        "Late Blight": "Apply Copper Oxychloride. Destroy infected leaves immediately.",
        "Healthy": "Your crop is looking great! Keep monitoring water levels."
    }
    return cures.get(disease_name, "Consult an expert.")

# This will run if you execute 'python main.py' directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)