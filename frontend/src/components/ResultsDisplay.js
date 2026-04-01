import React from 'react';
import '../styles/ResultsDisplay.css';

function ResultsDisplay({ prediction }) {
  const formatNumber = (num) => {
    return new Intl.NumberFormat('en-US', {
      maximumFractionDigits: 0,
    }).format(Math.round(num));
  };

  const getYieldCategory = (yield_value) => {
    if (yield_value > 150000) return { category: 'Excellent', emoji: '🌟', color: '#27ae60' };
    if (yield_value > 100000) return { category: 'Very Good', emoji: '✨', color: '#3498db' };
    if (yield_value > 50000) return { category: 'Good', emoji: '👍', color: '#f39c12' };
    return { category: 'Moderate', emoji: '📊', color: '#e74c3c' };
  };

  const yieldInfo = getYieldCategory(prediction.prediction);

  return (
    <div className="results-container">
      <div className="results-card">
        <div className="results-header">
          <h2>🎉 Prediction Results</h2>
          <p className="results-message">{prediction.message}</p>
        </div>

        <div className="results-content">
          <div className="result-item crop-info">
            <div className="result-label">Crop</div>
            <div className="result-value">{prediction.crop}</div>
          </div>

          <div className="result-item country-info">
            <div className="result-label">Country</div>
            <div className="result-value">{prediction.country}</div>
          </div>

          <div className="result-item month-info">
            <div className="result-label">Harvest Month</div>
            <div className="result-value">{prediction.month}/12</div>
          </div>

          <div className="yield-prediction">
            <div className="yield-icon" style={{ color: yieldInfo.color }}>
              {yieldInfo.emoji}
            </div>
            <div className="yield-value">
              {formatNumber(prediction.prediction)}
            </div>
            <div className="yield-unit">{prediction.unit}</div>
            <div className="yield-category" style={{ color: yieldInfo.color }}>
              {yieldInfo.category}
            </div>
          </div>

          <div className="yield-bar">
            <div className="yield-bar-fill" style={{
              width: `${Math.min((prediction.prediction / 200000) * 100, 100)}%`,
              backgroundColor: yieldInfo.color
            }}></div>
          </div>

          <div className="results-footer">
            <p>📈 Based on historical climate and agricultural data</p>
            <p>⚠️ This is a prediction. Actual yields may vary based on farming practices and unforeseen circumstances.</p>
          </div>
        </div>

        <div className="results-actions">
          <button className="action-btn download-btn" onClick={() => {
            const dataStr = JSON.stringify(prediction, null, 2);
            const dataBlob = new Blob([dataStr], { type: 'application/json' });
            const url = URL.createObjectURL(dataBlob);
            const link = document.createElement('a');
            link.href = url;
            link.download = `prediction_${prediction.crop}_${prediction.month}.json`;
            link.click();
          }}>
            📥 Download Report
          </button>
          <button className="action-btn share-btn" onClick={() => {
            const text = `I got a ${prediction.crop} yield prediction of ${formatNumber(prediction.prediction)} ${prediction.unit} for ${prediction.month}/12 using CropYield AI!`;
            navigator.clipboard.writeText(text);
            alert('Copied to clipboard!');
          }}>
            📢 Share Result
          </button>
        </div>
      </div>
    </div>
  );
}

export default ResultsDisplay;
