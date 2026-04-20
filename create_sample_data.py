"""
Script to create a sample Excel file with financial data for testing the dashboard.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def create_sample_data(num_days=30):
    """Create sample financial data for testing."""
    
    # Generate date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=num_days-1)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Generate revenue data with some randomness and trend
    np.random.seed(42)  # For reproducibility
    base_revenue = 1000
    trend = np.linspace(0, 500, num_days)
    noise = np.random.normal(0, 150, num_days)
    revenue = base_revenue + trend + noise
    revenue = np.maximum(revenue, 200)  # Ensure no negative revenue
    
    # Generate cost data (typically 50-70% of revenue with some variation)
    cost_ratio = np.random.uniform(0.5, 0.7, num_days)
    cost = revenue * cost_ratio
    
    # Create DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Revenue': np.round(revenue, 2),
        'Cost': np.round(cost, 2)
    })
    
    return df

def main():
    """Main function to create and save sample data."""
    
    print("Creating sample financial data...")
    
    # Create sample data
    df = create_sample_data(num_days=90)  # 3 months of data
    
    # Calculate some summary statistics
    total_revenue = df['Revenue'].sum()
    total_cost = df['Cost'].sum()
    profit = total_revenue - total_cost
    profit_margin = (profit / total_revenue) * 100 if total_revenue > 0 else 0
    
    # Print summary
    print(f"\nSample Data Summary:")
    print(f"  Time period: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}")
    print(f"  Number of days: {len(df)}")
    print(f"  Total Revenue: ${total_revenue:,.2f}")
    print(f"  Total Cost: ${total_cost:,.2f}")
    print(f"  Profit: ${profit:,.2f}")
    print(f"  Profit Margin: {profit_margin:.2f}%")
    
    # Save to Excel
    output_file = "sample_financial_data.xlsx"
    df.to_excel(output_file, index=False)
    
    print(f"\nSample data saved to: {output_file}")
    print("\nColumns in the file:")
    for col in df.columns:
        print(f"  - {col}")
    
    # Display first few rows
    print(f"\nFirst 5 rows of data:")
    print(df.head().to_string(index=False))
    
    return df

if __name__ == "__main__":
    main()