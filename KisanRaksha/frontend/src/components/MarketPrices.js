import React, { useState, useEffect } from 'react';
import axios from 'axios';

const MarketPrices = () => {
  const [prices, setPrices] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchMarketPrices();
  }, []);

  const fetchMarketPrices = async () => {
    try {
      const response = await axios.get('http://localhost:8000/market/prices');
      setPrices(response.data.prices);
    } catch (error) {
      console.error('Error fetching prices:', error);
    }
    setLoading(false);
  };

  return (
    <div className="market-prices">
      <h2>💰 Market Prices</h2>
      
      {loading ? (
        <p>Loading market data...</p>
      ) : (
        <div className="prices-grid">
          {prices.map((item, index) => (
            <div key={index} className="price-card">
              <h3>{item.crop}</h3>
              <p className="price">₹{item.price}</p>
              <p className="unit">{item.unit}</p>
              <p className="mandi">📍 {item.mandi}</p>
            </div>
          ))}
        </div>
      )}
      
      <button onClick={fetchMarketPrices} className="refresh-btn">
        🔄 Refresh Prices
      </button>
    </div>
  );
};

export default MarketPrices;