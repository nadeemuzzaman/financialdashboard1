# Financial Dashboard

A simple, beginner-friendly financial dashboard built with Python and Streamlit for analyzing revenue and cost data from Excel files.

## Features

- **Upload Excel Files**: Upload Excel files with columns: Date, Revenue, Cost
- **Financial Metrics**: Calculate total revenue, total cost, profit, and profit margin
- **Data Visualization**: Interactive charts showing trends over time
- **Data Export**: Download processed data and summary metrics
- **User-Friendly Interface**: Clean, intuitive interface with sidebar controls

## Requirements

- Python 3.8+
- Required packages (see `requirements.txt`):
  - streamlit
  - pandas
  - numpy
  - plotly
  - openpyxl

## Installation

1. Clone or download this repository
2. Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

1. Run the Streamlit app:

```bash
streamlit run app.py
```

Or if streamlit is not in PATH:

```bash
python -m streamlit run app.py
```

2. Open your web browser and go to `http://localhost:8501`
3. Use the sidebar to upload an Excel file
4. View the calculated metrics and visualizations

## Excel File Format

Your Excel file should have the following columns:

| Date       | Revenue | Cost   |
| ---------- | ------- | ------ |
| 2024-01-01 | 1000.00 | 600.00 |
| 2024-01-02 | 1200.00 | 700.00 |
| 2024-01-03 | 900.00  | 500.00 |

**Notes:**

- Date column should be in a recognizable date format
- Revenue and Cost columns should contain numeric values
- Additional columns will be ignored

## Sample Data

A sample Excel file `sample_financial_data.xlsx` is included for testing. You can also use the provided `sample_financial_data.csv` file.

## Features in Detail

### 1. File Upload

- Upload Excel files (.xlsx, .xls) via the sidebar
- Automatic validation of required columns
- Error handling for invalid files

### 2. Financial Metrics

- **Total Revenue**: Sum of all revenue values
- **Total Cost**: Sum of all cost values
- **Profit**: Revenue - Cost
- **Profit Margin**: (Profit / Revenue) × 100%
- **Average Daily Revenue/Cost**: Mean values per day
- **Date Range**: Start date, end date, and number of days

### 3. Data Visualization

- **Revenue & Cost Trend**: Line chart showing daily revenue and cost
- **Profit Analysis**: Bar chart showing daily profit
- **Profit Margin Trend**: Line chart showing profit margin percentage
- **Monthly Summary**: Grouped bar chart showing monthly totals

### 4. Data Export

- Download processed data as Excel file
- Includes both raw data and summary metrics
- Preserves all calculated columns (Profit, Profit Margin %)

### 5. User Interface

- Responsive layout that works on different screen sizes
- Sidebar for file upload and options
- Expandable sections for detailed information
- Clear error messages and instructions

## Code Structure

- `app.py` - Main Streamlit application
- `requirements.txt` - Python package dependencies
- `sample_financial_data.csv` - Sample data for testing
- `create_sample_data.py` - Script to generate sample data
- `create_sample_simple.py` - Simplified sample data generator

## Customization

The dashboard can be easily customized:

1. **Add New Metrics**: Modify the `calculate_metrics()` function in `app.py`
2. **Change Visualizations**: Update the Plotly chart configurations
3. **Support Additional File Formats**: Extend the file reading logic
4. **Add New Calculations**: Modify the data processing pipeline

## For Beginners

This project is designed to be beginner-friendly:

1. **Commented Code**: Each major section has explanatory comments
2. **Simple Structure**: Minimal dependencies and straightforward logic
3. **Error Handling**: Clear error messages help with troubleshooting
4. **Modular Design**: Functions are separated for easy understanding

## Common Issues

1. **File Not Found**: Ensure the Excel file path is correct
2. **Missing Columns**: Verify your Excel file has Date, Revenue, and Cost columns
3. **Date Format Issues**: Use standard date formats (YYYY-MM-DD)
4. **Package Installation**: Use `pip install -r requirements.txt` if packages are missing

## License

This project is open source and available for personal and commercial use.

## Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Data visualization with [Plotly](https://plotly.com/)
- Data processing with [Pandas](https://pandas.pydata.org/)

## Getting Help

If you encounter issues:

1. Check the error messages in the app
2. Verify your Excel file format
3. Ensure all required packages are installed
4. Review the console output for detailed error information
