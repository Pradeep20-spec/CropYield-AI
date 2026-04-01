import React from 'react';
import '../styles/Header.css';

function Header() {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo">
          <span className="logo-icon">🌾</span>
          <h1>CropYield AI</h1>
        </div>
        <p className="tagline">Predict Your Crop's Future</p>
      </div>
    </header>
  );
}

export default Header;
