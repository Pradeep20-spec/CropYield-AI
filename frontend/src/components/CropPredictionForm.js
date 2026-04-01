import React, { useState, useEffect } from 'react';
import '../styles/CropPredictionForm.css';

function CropPredictionForm({ onSubmit, loading }) {
  const [formData, setFormData] = useState({
    crop_name: '',
    month: 6,
    country: 'United States',
  });
  
  const [crops, setCrops] = useState([]);
  const [countries, setCountries] = useState([]);
  const [loadingData, setLoadingData] = useState(true);

  useEffect(() => {
    // Fetch crops and countries
    const fetchData = async () => {
      try {
        const cropsRes = await fetch('http://localhost:5000/api/crops');
        const countriesRes = await fetch('http://localhost:5000/api/countries');
        
        const cropsData = await cropsRes.json();
        const countriesData = await countriesRes.json();
        
        if (cropsData.status === 'success') {
          setCrops(cropsData.crops);
          if (cropsData.crops.length > 0) {
            setFormData(prev => ({...prev, crop_name: cropsData.crops[0]}));
          }
        }
        
        if (countriesData.status === 'success') {
          setCountries(countriesData.countries);
        }
      } catch (err) {
        console.error('Error fetching data:', err);
      } finally {
        setLoadingData(false);
      }
    };

    fetchData();
  }, []);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (formData.crop_name && formData.month) {
      onSubmit(formData);
    }
  };

  if (loadingData) {
    return <div className="loading">Loading crops and countries...</div>;
  }

  const monthNames = [
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December'
  ];

  return (
    <div className="form-container">
      <div className="form-box">
        <h2>🌱 Crop Yield Prediction</h2>
        <p className="form-description">
          Enter your crop details to predict the yield. 
          Our AI model analyzes environmental factors to forecast your harvest.
        </p>

        <form onSubmit={handleSubmit} className="prediction-form">
          <div className="form-group">
            <label htmlFor="crop">
              <span className="label-icon">🌽</span>
              Select Crop
            </label>
            <select
              id="crop"
              name="crop_name"
              value={formData.crop_name}
              onChange={handleChange}
              className="form-input select-input"
              required
            >
              <option value="">-- Choose a crop --</option>
              {crops.map(crop => (
                <option key={crop} value={crop}>{crop}</option>
              ))}
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="country">
              <span className="label-icon">🌍</span>
              Country/Region
            </label>
            <select
              id="country"
              name="country"
              value={formData.country}
              onChange={handleChange}
              className="form-input select-input"
              required
            >
              {countries.map(country => (
                <option key={country} value={country}>{country}</option>
              ))}
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="month">
              <span className="label-icon">📅</span>
              Harvest Month
            </label>
            <select
              id="month"
              name="month"
              value={formData.month}
              onChange={handleChange}
              className="form-input select-input"
              required
            >
              {monthNames.map((month, index) => (
                <option key={index + 1} value={index + 1}>
                  {month} ({index + 1})
                </option>
              ))}
            </select>
            <div className="month-preview">
              Selected: <strong>{monthNames[formData.month - 1]}</strong>
            </div>
          </div>

          <button 
            type="submit" 
            className="submit-btn"
            disabled={loading || !formData.crop_name}
          >
            {loading ? (
              <>
                <span className="spinner"></span>
                Analyzing...
              </>
            ) : (
              '🚀 Get Prediction'
            )}
          </button>
        </form>

        <div className="form-footer">
          <p>💡 <strong>Tip:</strong> Our model uses historical climate and agricultural data to make predictions.</p>
        </div>
      </div>
    </div>
  );
}

export default CropPredictionForm;
