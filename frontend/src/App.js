import React, { useState } from 'react';
import CropPredictionForm from './components/CropPredictionForm';
import ResultsDisplay from './components/ResultsDisplay';
import Header from './components/Header';
import './styles/App.css';

function App() {
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handlePredictionSubmit = async (formData) => {
    setLoading(true);
    setError(null);
    
    try {
      const response = await fetch('http://localhost:5000/api/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      });
      
      const result = await response.json();
      
      if (result.status === 'success') {
        setPrediction(result);
      } else {
        setError(result.message || 'Failed to get prediction');
      }
    } catch (err) {
      setError('Error connecting to prediction service. Make sure the backend is running on port 5000.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  const appStyle = {
    backgroundImage: `linear-gradient(135deg, rgba(102, 126, 234, 0.7) 0%, rgba(118, 75, 162, 0.7) 100%), url('/image.jpg')`,
    backgroundAttachment: 'fixed',
    backgroundSize: 'cover',
    backgroundPosition: 'center',
    backgroundRepeat: 'no-repeat',
  };

  return (
    <div className="app" style={appStyle}>
      <Header />
      <main className="app-main">
        <div className="container">
          <div className="content-wrapper">
            <CropPredictionForm 
              onSubmit={handlePredictionSubmit}
              loading={loading}
            />
            {error && <div className="error-message">{error}</div>}
            {prediction && <ResultsDisplay prediction={prediction} />}
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
