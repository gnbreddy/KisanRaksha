# KisanRaksha - AI-Powered Crop Disease & Market Linkage Platform

## Overview
KisanRaksha (Farmer's Protection) is an AI-powered platform that helps farmers detect crop diseases using computer vision and provides real-time market prices.

## Features
- 📱 PWA for offline capability
- 🔍 AI-powered disease detection
- 💰 Real-time market prices
- 📊 Scan history tracking
- 🌐 Works in low-network areas

## Tech Stack
- **Frontend**: React PWA
- **Backend**: FastAPI
- **AI**: TensorFlow/Keras CNN
- **Database**: PostgreSQL
- **Data Source**: data.gov.in

## Quick Start
1. Backend: `cd backend && pip install -r requirements.txt && uvicorn main:app --reload`
2. Frontend: `cd frontend && npm install && npm start`

## Project Structure
```
KisanRaksha/
├── backend/          # FastAPI backend
├── frontend/         # React PWA
├── ai-model/         # ML training & models
├── database/         # DB schemas & migrations
└── docs/            # Documentation
```