"""
Configuration settings for CropYield AI
"""

import os
from pathlib import Path

# Flask Configuration
DEBUG = True
TESTING = False
HOST = '0.0.0.0'
PORT = 5000

# CORS Configuration
CORS_ORIGINS = ['http://localhost:3000', 'http://localhost:5000', '*']

# Data Configuration
DATA_DIR = Path(__file__).parent.parent / 'data'
DATASET_FILE = DATA_DIR / 'yield_df.csv'

# Model Configuration
MODEL_CONFIG = {
    'n_estimators': 100,
    'random_state': 42,
    'n_jobs': -1,
    'max_depth': 15,
    'min_samples_split': 5,
    'min_samples_leaf': 2
}

# API Configuration
API_VERSION = '1.0.0'
API_TITLE = 'CropYield AI - Agricultural Yield Prediction API'

# Prediction Configuration
MIN_YIELD = 50
MAX_YIELD = 500000
DEFAULT_YEAR = 2013
DEFAULT_MONTH = 6

# Logging Configuration
LOG_LEVEL = 'INFO'
LOG_FILE = 'app.log'
