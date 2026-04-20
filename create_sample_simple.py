"""
Simple script to create sample Excel file for testing.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Create sample data
np.random.seed(42)
dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
revenue = np.random.uniform(800, 1500, 30)
cost = revenue * np.random.uniform(0.5, 0.7, 30)

df = pd.DataFrame({
    'Date': dates,
    'Revenue': np.round(revenue, 2),
    'Cost': np.round(cost, 2)
})

# Save to Excel
df.to_excel('sample_financial_data.xlsx', index=False)
print(f"Sample Excel file created: sample_financial_data.xlsx")
print(f"Shape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print("\nFirst 5 rows:")
print(df.head())