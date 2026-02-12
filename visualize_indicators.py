"""
Gambia Indicators Visualization
This script creates visualizations of AfroBarometer indicators for Gambia over time.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

def load_gambia_indicators(data_path='data/gambia_indicators.csv'):
    """Load Gambia indicators from CSV file."""
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Data file not found: {data_path}")
    return pd.read_csv(data_path)

def plot_single_indicator(df, indicator_name, output_path=None):
    """
    Plot a single indicator over time.
    
    Args:
        df: DataFrame containing indicators
        indicator_name: Name of the indicator to plot
        output_path: Optional path to save the figure
    """
    data = df[df['indicator'] == indicator_name].sort_values('year')
    
    plt.figure(figsize=(10, 6))
    plt.plot(data['year'], data['value'], marker='o', linewidth=2, markersize=8)
    plt.title(f'Gambia: {indicator_name.replace("_", " ").title()} Over Time', fontsize=14, fontweight='bold')
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Percentage (%)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"Saved plot to {output_path}")
    else:
        plt.show()
    
    plt.close()

def plot_all_indicators(df, output_path=None):
    """
    Plot all indicators on a single chart.
    
    Args:
        df: DataFrame containing indicators
        output_path: Optional path to save the figure
    """
    indicators = df['indicator'].unique()
    
    plt.figure(figsize=(14, 8))
    
    for indicator in indicators:
        data = df[df['indicator'] == indicator].sort_values('year')
        plt.plot(data['year'], data['value'], marker='o', linewidth=2, 
                markersize=6, label=indicator.replace('_', ' ').title())
    
    plt.title('Gambia: All AfroBarometer Indicators Over Time', fontsize=14, fontweight='bold')
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Percentage (%)', fontsize=12)
    plt.legend(loc='best', fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"Saved plot to {output_path}")
    else:
        plt.show()
    
    plt.close()

def plot_indicators_grid(df, output_path=None):
    """
    Plot all indicators in a grid layout.
    
    Args:
        df: DataFrame containing indicators
        output_path: Optional path to save the figure
    """
    indicators = sorted(df['indicator'].unique())
    n_indicators = len(indicators)
    
    # Calculate grid dimensions
    n_cols = 2
    n_rows = (n_indicators + n_cols - 1) // n_cols
    
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(14, 4*n_rows))
    axes = axes.flatten() if n_indicators > 1 else [axes]
    
    for idx, indicator in enumerate(indicators):
        data = df[df['indicator'] == indicator].sort_values('year')
        ax = axes[idx]
        ax.plot(data['year'], data['value'], marker='o', linewidth=2, markersize=6, color='#2E86AB')
        ax.set_title(indicator.replace('_', ' ').title(), fontweight='bold')
        ax.set_xlabel('Year')
        ax.set_ylabel('Percentage (%)')
        ax.grid(True, alpha=0.3)
    
    # Hide empty subplots
    for idx in range(n_indicators, len(axes)):
        axes[idx].set_visible(False)
    
    plt.suptitle('Gambia: AfroBarometer Indicators Over Time', fontsize=16, fontweight='bold', y=1.00)
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"Saved plot to {output_path}")
    else:
        plt.show()
    
    plt.close()

def main():
    """Main function to create visualizations."""
    try:
        # Load data
        df = load_gambia_indicators()
        
        # Create output directory for plots
        output_dir = 'output'
        os.makedirs(output_dir, exist_ok=True)
        
        # Create visualizations
        print("Creating visualizations...")
        
        # Plot all indicators on one chart
        plot_all_indicators(df, f'{output_dir}/gambia_all_indicators.png')
        
        # Plot indicators in a grid
        plot_indicators_grid(df, f'{output_dir}/gambia_indicators_grid.png')
        
        # Plot individual indicators
        for indicator in df['indicator'].unique():
            plot_single_indicator(df, indicator, 
                                f'{output_dir}/gambia_{indicator}.png')
        
        print(f"\nAll visualizations saved to {output_dir}/ directory")
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please ensure the data file exists in the data/ directory.")
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
