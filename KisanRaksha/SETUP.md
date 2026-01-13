# KisanRaksha Setup Guide

## Quick Start

### 1. Backend Setup
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### 2. Frontend Setup
```bash
cd frontend
npm install
npm start
```

### 3. Database Setup (Optional)
```bash
# Install PostgreSQL
# Create database: kisanraksha
# Run schema: psql -d kisanraksha -f database/schema.sql
```

## Development Workflow

1. **Test API**: Visit http://localhost:8000/docs
2. **Test Frontend**: Visit http://localhost:3000
3. **Upload Image**: Use the scan feature to test disease detection

## Next Steps

1. **Download PlantVillage Dataset**
   - Get from Kaggle: https://www.kaggle.com/datasets/arjuntejaswi/plant-village
   - Extract to: `ai-model/data/PlantVillage/`

2. **Train AI Model**
   ```bash
   cd ai-model/training
   python train_model.py
   ```

3. **Setup Data.gov.in API**
   - Register at: https://data.gov.in/
   - Get API key for market prices
   - Update `.env` file

4. **Deploy**
   ```bash
   docker-compose up -d
   ```

## Project Structure
```
KisanRaksha/
├── backend/              # FastAPI backend
│   ├── main.py          # Main API application
│   ├── requirements.txt # Python dependencies
│   └── models/          # Database models
├── frontend/            # React PWA
│   ├── src/
│   │   ├── components/  # React components
│   │   └── App.js       # Main app component
│   └── package.json     # Node dependencies
├── ai-model/            # Machine Learning
│   ├── training/        # Training scripts
│   ├── data/           # Datasets
│   └── models/         # Saved models
├── database/           # Database schemas
└── docs/              # Documentation
```