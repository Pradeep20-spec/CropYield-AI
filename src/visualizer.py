"""
Visualization functions for crop yield analysis.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path


# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)


def plot_distribution(df, column, output_dir='outputs'):
    """
    Plot distribution of a column.
    
    Args:
        df (pd.DataFrame): Dataset
        column (str): Column name
        output_dir (str): Output directory for saving plots
    """
    plt.figure(figsize=(10, 5))
    sns.histplot(data=df, x=column, kde=True, bins=30)
    plt.title(f'Distribution of {column}')
    plt.xlabel(column)
    plt.ylabel('Frequency')
    
    # Sanitize filename (replace special characters)
    safe_column = column.replace('/', '_').replace('\\', '_').replace(' ', '_')
    output_path = Path(output_dir) / f'{safe_column}_distribution.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {output_path}")
    plt.close()


def plot_correlation_heatmap(df, output_dir='outputs'):
    """
    Plot correlation heatmap.
    
    Args:
        df (pd.DataFrame): Dataset
        output_dir (str): Output directory for saving plots
    """
    numeric_df = df.select_dtypes(include=[np.number])
    
    plt.figure(figsize=(12, 8))
    sns.heatmap(numeric_df.corr(), annot=True, fmt='.2f', cmap='coolwarm', center=0)
    plt.title('Correlation Matrix')
    
    output_path = Path(output_dir) / 'correlation_heatmap.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {output_path}")
    plt.close()


def plot_scatter(df, x_col, y_col, output_dir='outputs'):
    """
    Plot scatter plot between two variables.
    
    Args:
        df (pd.DataFrame): Dataset
        x_col (str): X-axis column
        y_col (str): Y-axis column
        output_dir (str): Output directory for saving plots
    """
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x=x_col, y=y_col, alpha=0.6)
    plt.title(f'{y_col} vs {x_col}')
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    
    # Sanitize filenames
    safe_x = x_col.replace('/', '_').replace('\\', '_').replace(' ', '_')
    safe_y = y_col.replace('/', '_').replace('\\', '_').replace(' ', '_')
    output_path = Path(output_dir) / f'{safe_x}_vs_{safe_y}_scatter.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {output_path}")
    plt.close()


def plot_feature_importance(importance_df, output_dir='outputs'):
    """
    Plot feature importance bar chart.
    
    Args:
        importance_df (pd.DataFrame): Feature importance dataframe
        output_dir (str): Output directory for saving plots
    """
    if importance_df is None:
        return
    
    plt.figure(figsize=(10, 6))
    sns.barplot(data=importance_df.head(10), x='importance', y='feature', palette='viridis')
    plt.title('Top 10 Feature Importance')
    plt.xlabel('Importance Score')
    
    output_path = Path(output_dir) / 'feature_importance.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {output_path}")
    plt.close()


def plot_boxplot(df, column, group_by=None, output_dir='outputs'):
    """
    Plot boxplot for a column.
    
    Args:
        df (pd.DataFrame): Dataset
        column (str): Column to plot
        group_by (str): Column to group by (optional)
        output_dir (str): Output directory for saving plots
    """
    plt.figure(figsize=(10, 6))
    
    if group_by:
        sns.boxplot(data=df, x=group_by, y=column, palette='Set2')
        plt.title(f'{column} by {group_by}')
    else:
        sns.boxplot(data=df, y=column, palette='Set2')
        plt.title(f'Boxplot of {column}')
    
    plt.ylabel(column)
    
    # Sanitize filenames
    safe_column = column.replace('/', '_').replace('\\', '_').replace(' ', '_')
    if group_by:
        safe_group = group_by.replace('/', '_').replace('\\', '_').replace(' ', '_')
        filename = f'{safe_column}_by_{safe_group}_boxplot.png'
    else:
        filename = f'{safe_column}_boxplot.png'
    
    output_path = Path(output_dir) / filename
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {output_path}")
    plt.close()
