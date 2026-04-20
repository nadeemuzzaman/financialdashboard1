# Quick Start Guide

## Running the Financial Dashboard

### Option 1: Using Streamlit (Recommended)

1. Open a terminal/command prompt in the project directory
2. Run the app:
   ```bash
   python -m streamlit run app.py
   ```
3. Open your browser and go to: `http://localhost:8501`

### Option 2: Using Python Script

1. Make sure all dependencies are installed:
   ```bash
   pip install streamlit pandas numpy plotly openpyxl
   ```
2. Run the app as shown in Option 1

## Testing with Sample Data

1. Run the app using Option 1 above
2. In the sidebar, click "Browse files" or drag and drop
3. Select `sample_financial_data.csv` (or create your own Excel file)
4. View the calculated metrics and charts

## Creating Your Own Excel File

1. Open Excel or any spreadsheet software
2. Create three columns: **Date**, **Revenue**, **Cost**
3. Fill in your financial data
4. Save as `.xlsx` or `.xls` format
5. Upload to the dashboard

## Troubleshooting

### "streamlit is not recognized"

- Use: `python -m streamlit run app.py` instead of just `streamlit run app.py`

### Missing Packages

- Install with: `pip install -r requirements.txt`

### File Upload Errors

- Ensure your Excel file has the correct column names
- Check that dates are in a recognizable format
- Verify that revenue and cost columns contain numbers

### App Not Starting

- Check if port 8501 is already in use
- Try a different port: `streamlit run app.py --server.port 8502`

## Next Steps

1. **Customize Calculations**: Edit `app.py` to add new metrics
2. **Add More Visualizations**: Modify the Plotly charts in the code
3. **Deploy Online**: Consider deploying to Streamlit Cloud for sharing
4. **Add Authentication**: Implement user login for sensitive financial data

## Need Help?

- Review the `README.md` for detailed documentation
- Check the console output for error messages
- Verify your Python environment and package versions
