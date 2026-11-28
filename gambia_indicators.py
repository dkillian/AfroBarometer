"""
Gambia Indicators Tracker
This script loads and displays AfroBarometer indicators for Gambia over time.
"""

import pandas as pd
import os

def load_gambia_indicators(data_path='data/gambia_indicators.csv'):
    """
    Load Gambia indicators from CSV file.
    
    Args:
        data_path: Path to the CSV file containing indicators
        
    Returns:
        pandas DataFrame with the indicators
    """
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Data file not found: {data_path}")
    
    df = pd.read_csv(data_path)
    return df

def get_indicator_over_time(df, indicator_name):
    """
    Get a specific indicator's values over time.
    
    Args:
        df: DataFrame containing indicators
        indicator_name: Name of the indicator to retrieve
        
    Returns:
        DataFrame filtered to the specified indicator
    """
    return df[df['indicator'] == indicator_name].sort_values('year')

def display_all_indicators(df):
    """
    Display all indicators by year.
    
    Args:
        df: DataFrame containing indicators
    """
    print("Gambia AfroBarometer Indicators\n" + "="*50)
    
    for year in sorted(df['year'].unique()):
        print(f"\nYear: {year}")
        print("-" * 50)
        year_data = df[df['year'] == year]
        for _, row in year_data.iterrows():
            print(f"  {row['indicator']}: {row['value']:.1f}%")
            print(f"    ({row['description']})")

def get_available_indicators(df):
    """
    Get list of all available indicators.
    
    Args:
        df: DataFrame containing indicators
        
    Returns:
        List of unique indicator names
    """
    return df['indicator'].unique().tolist()

def main():
    """Main function to demonstrate the indicators tracker."""
    try:
        # Load data
        df = load_gambia_indicators()
        
        print("Available indicators:")
        for indicator in get_available_indicators(df):
            print(f"  - {indicator}")
        
        print("\n")
        
        # Display all indicators
        display_all_indicators(df)
        
        # Example: Get specific indicator over time
        print("\n\nDemocracy Satisfaction Over Time:")
        print("="*50)
        democracy_data = get_indicator_over_time(df, 'democracy_satisfaction')
        for _, row in democracy_data.iterrows():
            print(f"{row['year']}: {row['value']:.1f}%")
            
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please ensure the data file exists in the data/ directory.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
