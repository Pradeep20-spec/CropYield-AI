"""
Analysis functions for crop yield data.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score


def correlation_analysis(df, target_column='hg/ha_yield'):
    """
    Perform correlation analysis on the dataset.
    
    Args:
        df (pd.DataFrame): Dataset
        target_column (str): Name of the target column
        
    Returns:
        pd.Series: Correlation with target variable
    """
    # Keep only numeric columns
    numeric_df = df.select_dtypes(include=[np.number])
    
    # Remove unnamed columns from analysis
    numeric_df = numeric_df.drop(columns=[col for col in numeric_df.columns if 'Unnamed' in col], errors='ignore')
    
    if target_column not in numeric_df.columns:
        print(f"⚠️  Target column '{target_column}' not found. Available columns: {numeric_df.columns.tolist()}")
        return None
    
    correlations = numeric_df.corr()[target_column].sort_values(ascending=False)
    print("\n=== Correlation with Crop Yield ===")
    print(correlations)
    return correlations


def summary_statistics(df):
    """
    Generate summary statistics for the dataset.
    
    Args:
        df (pd.DataFrame): Dataset
        
    Returns:
        pd.DataFrame: Summary statistics
    """
    print("\n=== Summary Statistics ===")
    summary = df.describe()
    print(summary)
    return summary


def feature_importance_analysis(df, target_column='hg/ha_yield'):
    """
    Analyze feature importance using Random Forest.
    
    Args:
        df (pd.DataFrame): Dataset
        target_column (str): Name of the target column
        
    Returns:
        pd.DataFrame: Feature importance scores
    """
    numeric_df = df.select_dtypes(include=[np.number])
    
    # Remove unnamed columns
    numeric_df = numeric_df.drop(columns=[col for col in numeric_df.columns if 'Unnamed' in col], errors='ignore')
    
    if target_column not in numeric_df.columns:
        print(f"✗ Target column '{target_column}' not found")
        return None
    
    X = numeric_df.drop(columns=[target_column])
    y = numeric_df[target_column]
    
    # Train Random Forest
    model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X, y)
    
    # Get feature importance
    importance = pd.DataFrame({
        'feature': X.columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print("\n=== Feature Importance ===")
    print(importance)
    return importance


def predictive_model(df, target_column='hg/ha_yield', test_size=0.2):
    """
    Build a predictive model for crop yield.
    
    Args:
        df (pd.DataFrame): Dataset
        target_column (str): Name of the target column
        test_size (float): Proportion of test set
        
    Returns:
        dict: Model performance metrics
    """
    numeric_df = df.select_dtypes(include=[np.number])
    
    # Remove unnamed columns
    numeric_df = numeric_df.drop(columns=[col for col in numeric_df.columns if 'Unnamed' in col], errors='ignore')
    
    X = numeric_df.drop(columns=[target_column])
    y = numeric_df[target_column]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42)
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test_scaled)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    results = {
        'model': model,
        'scaler': scaler,
        'mse': mse,
        'r2': r2,
        'rmse': np.sqrt(mse)
    }
    
    print("\n=== Model Performance ===")
    print(f"R² Score: {r2:.4f}")
    print(f"RMSE: {results['rmse']:.4f}")
    print(f"MSE: {mse:.4f}")
    
    return results
