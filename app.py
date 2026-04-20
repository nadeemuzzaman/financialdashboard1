"""
Financial Dashboard - Streamlit App
A simple dashboard for analyzing revenue and cost data from Excel files.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from io import BytesIO

# Set page configuration
st.set_page_config(
    page_title="Financial Dashboard",
    page_icon="📊",
    layout="wide"
)

# App title and description
st.title("📊 Financial Dashboard")
st.markdown("""
This dashboard helps you analyze financial data from Excel files.
Upload an Excel file with columns: **Date**, **Revenue**, **Cost**.
The app will calculate total revenue, total cost, profit, and profit margin.
""")

# Sidebar for file upload
st.sidebar.header("Upload Your Data")
uploaded_file = st.sidebar.file_uploader(
    "Choose an Excel file",
    type=["xlsx", "xls"],
    help="Upload an Excel file with columns: Date, Revenue, Cost"
)

# Sidebar for additional options
st.sidebar.header("Options")
show_raw_data = st.sidebar.checkbox("Show raw data", value=True)
show_charts = st.sidebar.checkbox("Show charts", value=True)

# Initialize session state for data
if 'df' not in st.session_state:
    st.session_state.df = None
if 'metrics' not in st.session_state:
    st.session_state.metrics = {}

# Function to calculate metrics
def calculate_metrics(df):
    """Calculate financial metrics from the dataframe."""
    metrics = {}
    
    # Calculate totals
    metrics['total_revenue'] = df['Revenue'].sum()
    metrics['total_cost'] = df['Cost'].sum()
    metrics['profit'] = metrics['total_revenue'] - metrics['total_cost']
    
    # Calculate profit margin (avoid division by zero)
    if metrics['total_revenue'] != 0:
        metrics['profit_margin'] = (metrics['profit'] / metrics['total_revenue']) * 100
    else:
        metrics['profit_margin'] = 0
    
    # Calculate averages
    metrics['avg_revenue'] = df['Revenue'].mean()
    metrics['avg_cost'] = df['Cost'].mean()
    
    # Calculate date range
    metrics['start_date'] = df['Date'].min()
    metrics['end_date'] = df['Date'].max()
    metrics['num_days'] = (df['Date'].max() - df['Date'].min()).days + 1
    
    return metrics

# Main content area
if uploaded_file is not None:
    try:
        # Read the Excel file
        df = pd.read_excel(uploaded_file)
        
        # Validate required columns
        required_columns = ['Date', 'Revenue', 'Cost']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            st.error(f"Missing required columns: {', '.join(missing_columns)}")
            st.info("Please upload an Excel file with columns: Date, Revenue, Cost")
        else:
            # Convert Date column to datetime if it's not already
            df['Date'] = pd.to_datetime(df['Date'])
            
            # Sort by date
            df = df.sort_values('Date')
            
            # Calculate profit column
            df['Profit'] = df['Revenue'] - df['Cost']
            
            # Calculate profit margin percentage
            df['Profit Margin %'] = np.where(
                df['Revenue'] != 0,
                (df['Profit'] / df['Revenue']) * 100,
                0
            )
            
            # Store in session state
            st.session_state.df = df
            st.session_state.metrics = calculate_metrics(df)
            
            # Display success message
            st.success(f"✅ File loaded successfully! {len(df)} records found.")
            
            # Display metrics in columns
            st.header("📈 Key Financial Metrics")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    label="Total Revenue",
                    value=f"${st.session_state.metrics['total_revenue']:,.2f}",
                    delta=None
                )
            
            with col2:
                st.metric(
                    label="Total Cost",
                    value=f"${st.session_state.metrics['total_cost']:,.2f}",
                    delta=None
                )
            
            with col3:
                st.metric(
                    label="Profit",
                    value=f"${st.session_state.metrics['profit']:,.2f}",
                    delta=None
                )
            
            with col4:
                st.metric(
                    label="Profit Margin",
                    value=f"{st.session_state.metrics['profit_margin']:.2f}%",
                    delta=None
                )
            
            # Display additional metrics
            st.subheader("Additional Insights")
            
            col5, col6, col7 = st.columns(3)
            
            with col5:
                st.metric(
                    label="Average Daily Revenue",
                    value=f"${st.session_state.metrics['avg_revenue']:,.2f}"
                )
            
            with col6:
                st.metric(
                    label="Average Daily Cost",
                    value=f"${st.session_state.metrics['avg_cost']:,.2f}"
                )
            
            with col7:
                st.metric(
                    label="Date Range",
                    value=f"{st.session_state.metrics['num_days']} days"
                )
            
            # Show raw data if selected
            if show_raw_data:
                st.header("📋 Data Preview")
                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )
                
                # Show data summary
                with st.expander("Data Summary"):
                    st.write(f"**Shape:** {df.shape[0]} rows × {df.shape[1]} columns")
                    st.write(f"**Date Range:** {st.session_state.metrics['start_date'].strftime('%Y-%m-%d')} to {st.session_state.metrics['end_date'].strftime('%Y-%m-%d')}")
                    
                    # Display column info
                    st.write("**Column Information:**")
                    col_info = pd.DataFrame({
                        'Column': df.columns,
                        'Data Type': df.dtypes.astype(str),
                        'Non-Null Count': df.notnull().sum(),
                        'Null Count': df.isnull().sum()
                    })
                    st.dataframe(col_info, use_container_width=True, hide_index=True)
            
            # Show charts if selected
            if show_charts:
                st.header("📊 Visualizations")
                
                tab1, tab2, tab3 = st.tabs(["Revenue & Cost Trend", "Profit Analysis", "Monthly Summary"])
                
                with tab1:
                    # Create line chart for revenue and cost over time
                    fig1 = px.line(
                        df,
                        x='Date',
                        y=['Revenue', 'Cost'],
                        title='Revenue and Cost Over Time',
                        labels={'value': 'Amount ($)', 'variable': 'Metric'},
                        color_discrete_map={'Revenue': '#2E86AB', 'Cost': '#A23B72'}
                    )
                    fig1.update_layout(
                        xaxis_title='Date',
                        yaxis_title='Amount ($)',
                        hovermode='x unified'
                    )
                    st.plotly_chart(fig1, use_container_width=True)
                
                with tab2:
                    # Create bar chart for profit
                    fig2 = px.bar(
                        df,
                        x='Date',
                        y='Profit',
                        title='Daily Profit',
                        color='Profit',
                        color_continuous_scale='RdYlGn',
                        labels={'Profit': 'Profit ($)'}
                    )
                    fig2.update_layout(
                        xaxis_title='Date',
                        yaxis_title='Profit ($)'
                    )
                    st.plotly_chart(fig2, use_container_width=True)
                    
                    # Profit margin line chart
                    fig3 = px.line(
                        df,
                        x='Date',
                        y='Profit Margin %',
                        title='Profit Margin Trend',
                        labels={'Profit Margin %': 'Profit Margin (%)'}
                    )
                    fig3.update_layout(
                        xaxis_title='Date',
                        yaxis_title='Profit Margin (%)',
                        hovermode='x unified'
                    )
                    st.plotly_chart(fig3, use_container_width=True)
                
                with tab3:
                    # Create monthly summary
                    df_monthly = df.copy()
                    df_monthly['YearMonth'] = df_monthly['Date'].dt.to_period('M').astype(str)
                    
                    monthly_summary = df_monthly.groupby('YearMonth').agg({
                        'Revenue': 'sum',
                        'Cost': 'sum',
                        'Profit': 'sum'
                    }).reset_index()
                    
                    monthly_summary['Profit Margin %'] = (monthly_summary['Profit'] / monthly_summary['Revenue']) * 100
                    
                    fig4 = px.bar(
                        monthly_summary,
                        x='YearMonth',
                        y=['Revenue', 'Cost', 'Profit'],
                        title='Monthly Financial Summary',
                        barmode='group',
                        labels={'value': 'Amount ($)', 'variable': 'Metric'}
                    )
                    fig4.update_layout(
                        xaxis_title='Month',
                        yaxis_title='Amount ($)',
                        xaxis_tickangle=45
                    )
                    st.plotly_chart(fig4, use_container_width=True)
            
            # Download processed data
            st.header("💾 Export Results")
            
            # Create download button for processed data
            output = BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Processed Data')
                
                # Create summary sheet
                summary_data = {
                    'Metric': ['Total Revenue', 'Total Cost', 'Profit', 'Profit Margin %', 
                              'Average Daily Revenue', 'Average Daily Cost', 'Date Range Start', 
                              'Date Range End', 'Number of Days'],
                    'Value': [
                        f"${st.session_state.metrics['total_revenue']:,.2f}",
                        f"${st.session_state.metrics['total_cost']:,.2f}",
                        f"${st.session_state.metrics['profit']:,.2f}",
                        f"{st.session_state.metrics['profit_margin']:.2f}%",
                        f"${st.session_state.metrics['avg_revenue']:,.2f}",
                        f"${st.session_state.metrics['avg_cost']:,.2f}",
                        st.session_state.metrics['start_date'].strftime('%Y-%m-%d'),
                        st.session_state.metrics['end_date'].strftime('%Y-%m-%d'),
                        st.session_state.metrics['num_days']
                    ]
                }
                summary_df = pd.DataFrame(summary_data)
                summary_df.to_excel(writer, index=False, sheet_name='Summary')
            
            output.seek(0)
            
            st.download_button(
                label="📥 Download Processed Data (Excel)",
                data=output,
                file_name="financial_analysis_results.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                help="Download the processed data and summary metrics as an Excel file"
            )
    
    except Exception as e:
        st.error(f"Error reading file: {str(e)}")
        st.info("Please make sure you're uploading a valid Excel file with the correct format.")

else:
    # Show instructions when no file is uploaded
    st.info("👈 Please upload an Excel file using the sidebar to get started.")
    
    # Example data structure
    with st.expander("📋 Expected Excel File Format"):
        st.markdown("""
        Your Excel file should have the following columns:
        
        | Date | Revenue | Cost |
        |------|---------|------|
        | 2024-01-01 | 1000 | 600 |
        | 2024-01-02 | 1200 | 700 |
        | 2024-01-03 | 900 | 500 |
        
        **Notes:**
        - Date column should be in a recognizable date format
        - Revenue and Cost columns should contain numeric values
        - Additional columns will be ignored
        """)
        
        # Create example dataframe
        example_data = {
            'Date': pd.date_range('2024-01-01', periods=5),
            'Revenue': [1000, 1200, 900, 1100, 1300],
            'Cost': [600, 700, 500, 650, 750]
        }
        example_df = pd.DataFrame(example_data)
        st.dataframe(example_df, use_container_width=True, hide_index=True)

# Footer
st.markdown("---")
st.markdown("""
**Financial Dashboard** • Built with Streamlit and Pandas  
For finance professionals to analyze revenue and cost data
""")