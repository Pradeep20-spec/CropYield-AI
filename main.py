"""
Main script for crop yield analysis.
"""

from pathlib import Path
from src.data_loader import load_data, clean_data, get_data_info
from src.analysis import (
    correlation_analysis, 
    summary_statistics, 
    feature_importance_analysis,
    predictive_model
)
from src.visualizer import (
    plot_distribution,
    plot_correlation_heatmap,
    plot_feature_importance,
    plot_boxplot
)


def main():
    """Main analysis pipeline."""
    
    print("=" * 50)
    print("CROP YIELD ANALYSIS")
    print("=" * 50)
    
    # Define paths
    data_dir = Path('data')
    output_dir = Path('outputs')
    
    # Load data
    print("\n[1/6] Loading data...")
    
    # Auto-detect and load the dataset
    df = load_data()
    if df is None:
        return
    
    # Clean data
    print("\n[2/6] Cleaning data...")
    df = clean_data(df)
    if df is None:
        return
    
    # Display data info
    print("\n[3/6] Data overview...")
    get_data_info(df)
    
    # Correlation analysis
    print("\n[4/6] Correlation analysis...")
    correlation_analysis(df)
    
    # Summary statistics
    print("\n[5/6] Summary statistics...")
    summary_statistics(df)
    
    # Feature importance analysis
    print("\n[6/6] Building predictive model...")
    importance_df = feature_importance_analysis(df)
    results = predictive_model(df)
    
    # Generate visualizations
    print("\n" + "=" * 50)
    print("GENERATING VISUALIZATIONS")
    print("=" * 50)
    
    # Create output directory if it doesn't exist
    output_dir.mkdir(exist_ok=True)
    
    numeric_cols = df.select_dtypes(include=['number']).columns
    
    # Plot distributions for key columns
    for col in numeric_cols[:3]:  # First 3 numeric columns
        plot_distribution(df, col, output_dir)
    
    # Plot correlations
    plot_correlation_heatmap(df, output_dir)
    
    # Plot feature importance
    if importance_df is not None:
        plot_feature_importance(importance_df, output_dir)
    
    # Plot boxplots
    if 'hg/ha_yield' in numeric_cols:
        from src.visualizer import plot_boxplot
        plot_boxplot(df, 'hg/ha_yield', output_dir=output_dir)
    elif 'yield' in numeric_cols:
        from src.visualizer import plot_boxplot
        plot_boxplot(df, 'yield', output_dir=output_dir)
    
    print("\n" + "=" * 50)
    print("ANALYSIS COMPLETE!")
    print("=" * 50)
    print(f"\n✓ All results saved to: {output_dir.absolute()}")


if __name__ == '__main__':
    main()
