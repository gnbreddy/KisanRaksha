-- Create the Users table
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    phone_number VARCHAR(15) UNIQUE NOT NULL,
    full_name VARCHAR(100),
    location_lat FLOAT,
    location_long FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create the Scans table (Links to Users)
CREATE TABLE IF NOT EXISTS scans (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    image_url TEXT NOT NULL,  -- We'll store the path to the image, not the blob
    disease_detected VARCHAR(100),
    confidence_score FLOAT,
    scan_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create Market Prices Cache (to avoid hitting Gov API too often)
CREATE TABLE IF NOT EXISTS market_prices (
    id SERIAL PRIMARY KEY,
    mandi_name VARCHAR(100),
    commodity VARCHAR(100),
    price_per_quintal FLOAT,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);