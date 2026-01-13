import React, { useState } from 'react';
import axios from 'axios';
import './CropScanner.css';

const CropScanner = () => {
  const [selectedFile, setSelectedFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleFileSelect = (event) => {
    const file = event.target.files[0];
    if (file) {
      setSelectedFile(file);
      setPreview(URL.createObjectURL(file));
      setResult(null);
      setError(null);
    }
  };

  const handleScan = async () => {
    if (!selectedFile) return;

    setLoading(true);
    setError(null);

    const formData = new FormData();
    formData.append("file", selectedFile);

    try {
      const response = await axios.post('http://localhost:8000/predict/disease', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setResult(response.data);
    } catch (err) {
      console.error(err);
      setError("Failed to connect to the AI Doctor. Is the backend running?");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="scanner-container">
      <div className="card">
        <h2>🌿 KisanRaksha AI</h2>
        <p className="subtitle">Upload a photo or use your camera to detect crop diseases.</p>

        <div className="upload-section">
          <input
            type="file"
            accept="image/*"
            id="file-input"
            capture="environment"
            onChange={handleFileSelect}
            hidden
          />
          <label htmlFor="file-input" className="upload-btn">
            {preview ? "Retake Photo" : "📷 Take Photo / Upload"}
          </label>
        </div>

        {preview && (
          <div className="preview-box">
            <img src={preview} alt="Crop Preview" className="preview-img" />
          </div>
        )}

        {selectedFile && !loading && !result && (
          <button onClick={handleScan} className="scan-btn">
            🔍 Analyze Crop
          </button>
        )}

        {loading && <div className="loader">Analyzing leaf patterns...</div>}

        {error && <div className="error-msg">{error}</div>}

        {result && (
          <div className={`result-box ${result.disease === 'Healthy' ? 'safe' : 'danger'}`}>
            <h3>Diagnosis: {result.disease}</h3>
            <p className="confidence">Confidence: {(result.confidence * 100).toFixed(1)}%</p>
            
            <div className="cure-info">
              <strong>👨‍⚕️ Recommendation:</strong>
              <p>{result.cure}</p>
            </div>
            
            <button onClick={() => {setResult(null); setPreview(null); setSelectedFile(null);}} className="reset-btn">
              Check Another Plant
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

export default CropScanner;