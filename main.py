import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import google.generativeai as genai
import os
from dotenv import load_dotenv
import json

# Load environment
load_dotenv("keys.env")
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Page config
st.set_page_config(
    page_title="AI Data Dashboard",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #1e2130;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #2e3650;
    }
    .chart-container {
        background-color: #1e2130;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize model
@st.cache_resource
def get_model():
    return genai.GenerativeModel('gemini-2.0-flash')

model = get_model()

# Title
st.title("📊 AI-Powered Data Analysis Dashboard")
st.caption("Upload your data and get instant insights with AI")

# Initialize session state
if 'df' not in st.session_state:
    st.session_state.df = None
if 'insights' not in st.session_state:
    st.session_state.insights = None

# Sidebar - File Upload
with st.sidebar:
    st.header("📤 Upload Data")
    
    uploaded_file = st.file_uploader(
        "Choose CSV or Excel file",
        type=['csv', 'xlsx', 'xls'],
        help="Upload your dataset for analysis"
    )
    
    if uploaded_file:
        try:
            # Read file
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.session_state.df = df
            st.success(f"✅ Loaded {len(df)} rows, {len(df.columns)} columns")
            
        except Exception as e:
            st.error(f"Error loading file: {str(e)}")
    
    st.divider()
    
    # Sample datasets
    st.subheader("📦 Try Sample Data")
    if st.button("Load Sales Sample"):
        # Create sample sales data
        sample_data = {
            'Date': pd.date_range('2024-01-01', periods=100),
            'Product': ['Laptop', 'Phone', 'Tablet', 'Headphones'] * 25,
            'Sales': [15000, 8000, 12000, 2000] * 25 + [500] * 0,
            'Region': ['North', 'South', 'East', 'West'] * 25,
            'Quantity': [10, 15, 8, 20] * 25
        }
        st.session_state.df = pd.DataFrame(sample_data)
        st.success("✅ Sample data loaded!")
        st.rerun()
    
    st.divider()
    
    if st.session_state.df is not None:
        st.subheader("📋 Dataset Info")
        st.write(f"**Rows:** {len(st.session_state.df)}")
        st.write(f"**Columns:** {len(st.session_state.df.columns)}")
        st.write(f"**Size:** {st.session_state.df.memory_usage(deep=True).sum() / 1024:.2f} KB")

# Main content
if st.session_state.df is not None:
    df = st.session_state.df
    
    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "📈 Visualizations", "🤖 AI Insights", "📥 Export"])
    
    # TAB 1: OVERVIEW
    with tab1:
        st.subheader("📋 Data Preview")
        
        # Show first few rows
        st.dataframe(df.head(10), use_container_width=True)
        
        st.divider()
        
        # Summary statistics
        st.subheader("📊 Summary Statistics")
        
        # Numeric columns stats
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        
        if numeric_cols:
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Rows", len(df))
            with col2:
                st.metric("Numeric Columns", len(numeric_cols))
            with col3:
                st.metric("Text Columns", len(df.columns) - len(numeric_cols))
            with col4:
                st.metric("Missing Values", df.isnull().sum().sum())
            
            st.divider()
            
            # Statistical summary
            st.write("**Numeric Columns Summary:**")
            st.dataframe(df[numeric_cols].describe(), use_container_width=True)
        
        # Column types
        st.divider()
        st.subheader("🔍 Column Information")
        
        col_info = pd.DataFrame({
            'Column': df.columns,
            'Type': df.dtypes.astype(str),
            'Non-Null Count': df.count(),
            'Null Count': df.isnull().sum(),
            'Unique Values': df.nunique()
        })
        
        st.dataframe(col_info, use_container_width=True)
    
    # TAB 2: VISUALIZATIONS
    with tab2:
        st.subheader("📈 Interactive Visualizations")
        
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        if numeric_cols:
            # Chart type selection
            col1, col2 = st.columns(2)
            
            with col1:
                chart_type = st.selectbox(
                    "Chart Type",
                    ["Line Chart", "Bar Chart", "Scatter Plot", "Histogram", "Box Plot", "Pie Chart"]
                )
            
            with col2:
                if chart_type in ["Line Chart", "Bar Chart", "Scatter Plot"]:
                    y_column = st.selectbox("Y-axis (Numeric)", numeric_cols)
                    if chart_type == "Scatter Plot":
                        x_column = st.selectbox("X-axis (Numeric)", numeric_cols)
                elif chart_type == "Pie Chart":
                    pie_values = st.selectbox("Values", numeric_cols)
                    pie_names = st.selectbox("Labels", categorical_cols if categorical_cols else numeric_cols)
                else:
                    y_column = st.selectbox("Column", numeric_cols)
            
            # Generate chart
            st.divider()
            
            try:
                if chart_type == "Line Chart":
                    fig = px.line(df, y=y_column, title=f"{y_column} Over Time")
                    
                elif chart_type == "Bar Chart":
                    if categorical_cols:
                        x_col = st.selectbox("Group By", categorical_cols)
                        fig = px.bar(df, x=x_col, y=y_column, title=f"{y_column} by {x_col}")
                    else:
                        fig = px.bar(df, y=y_column, title=f"{y_column} Distribution")
                    
                elif chart_type == "Scatter Plot":
                    color_col = st.selectbox("Color By (Optional)", [None] + categorical_cols)
                    fig = px.scatter(df, x=x_column, y=y_column, color=color_col,
                                   title=f"{y_column} vs {x_column}")
                    
                elif chart_type == "Histogram":
                    fig = px.histogram(df, x=y_column, title=f"{y_column} Distribution")
                    
                elif chart_type == "Box Plot":
                    if categorical_cols:
                        x_col = st.selectbox("Group By", [None] + categorical_cols)
                        fig = px.box(df, x=x_col, y=y_column, title=f"{y_column} Box Plot")
                    else:
                        fig = px.box(df, y=y_column, title=f"{y_column} Box Plot")
                    
                elif chart_type == "Pie Chart":
                    # Aggregate data for pie chart
                    pie_data = df.groupby(pie_names)[pie_values].sum().reset_index()
                    fig = px.pie(pie_data, values=pie_values, names=pie_names,
                               title=f"{pie_values} by {pie_names}")
                
                # Display chart
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception as e:
                st.error(f"Error creating chart: {str(e)}")
        
        else:
            st.info("No numeric columns found for visualization.")
        
        # Multiple charts
        st.divider()
        st.subheader("📊 Quick Stats Dashboard")
        
        if numeric_cols:
            # Create multiple charts in grid
            cols = st.columns(2)
            
            for idx, col in enumerate(numeric_cols[:4]):  # Show first 4 numeric columns
                with cols[idx % 2]:
                    fig = px.histogram(df, x=col, title=f"{col} Distribution")
                    fig.update_layout(height=300)
                    st.plotly_chart(fig, use_container_width=True)
    
    # TAB 3: AI INSIGHTS
    with tab3:
        st.subheader("🤖 AI-Generated Insights")
        
        if st.button("🔍 Generate Insights", use_container_width=True):
            with st.spinner("Analyzing data with AI..."):
                try:
                    # Prepare data summary for AI
                    data_summary = {
                        'rows': len(df),
                        'columns': list(df.columns),
                        'numeric_stats': df.describe().to_dict() if numeric_cols else {},
                        'sample_data': df.head(5).to_dict(),
                        'missing_values': df.isnull().sum().to_dict(),
                        'correlations': df[numeric_cols].corr().to_dict() if len(numeric_cols) > 1 else {}
                    }
                    
                    prompt = f"""Analyze this dataset and provide detailed insights:

Dataset Summary:
- Total Rows: {data_summary['rows']}
- Columns: {', '.join(data_summary['columns'])}

Statistical Summary:
{json.dumps(data_summary['numeric_stats'], indent=2)}

Sample Data:
{df.head(5).to_string()}

Please provide:
1. **Key Findings:** What are the most important patterns or trends?
2. **Data Quality:** Any issues with missing values or data quality?
3. **Recommendations:** What actions should be taken based on this data?
4. **Interesting Patterns:** Any correlations or anomalies?
5. **Business Insights:** What does this data tell us?

Format the response in clear sections with bullet points."""

                    response = model.generate_content(prompt)
                    insights = response.text
                    
                    st.session_state.insights = insights
                    
                    # Display insights
                    st.markdown(insights)
                    
                    # Download insights
                    st.download_button(
                        label="📥 Download Insights",
                        data=insights,
                        file_name="data_insights.txt",
                        mime="text/plain"
                    )
                    
                except Exception as e:
                    st.error(f"Error generating insights: {str(e)}")
        
        elif st.session_state.insights:
            st.markdown(st.session_state.insights)
            
            st.download_button(
                label="📥 Download Insights",
                data=st.session_state.insights,
                file_name="data_insights.txt",
                mime="text/plain"
            )
        
        st.divider()
        
        # Custom question about data
        st.subheader("💬 Ask Questions About Your Data")
        
        question = st.text_input("Ask anything about this dataset:")
        
        if st.button("Get Answer") and question:
            with st.spinner("Thinking..."):
                try:
                    prompt = f"""Based on this dataset:

{df.head(10).to_string()}

Statistical Summary:
{df.describe().to_string() if numeric_cols else 'No numeric data'}

Question: {question}

Provide a detailed answer based on the data."""

                    response = model.generate_content(prompt)
                    st.markdown("**Answer:**")
                    st.markdown(response.text)
                    
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    # TAB 4: EXPORT
    with tab4:
        st.subheader("📥 Export Data")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Export filtered data
            st.write("**Export Current Data:**")
            
            csv = df.to_csv(index=False)
            st.download_button(
                label="📄 Download as CSV",
                data=csv,
                file_name="analyzed_data.csv",
                mime="text/csv",
                use_container_width=True
            )
            
            # Excel export
            import io
            buffer = io.BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Data')
            
            st.download_button(
                label="📊 Download as Excel",
                data=buffer.getvalue(),
                file_name="analyzed_data.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )
        
        with col2:
            # Export insights
            if st.session_state.insights:
                st.write("**Export Insights:**")
                
                st.download_button(
                    label="📝 Download Insights (TXT)",
                    data=st.session_state.insights,
                    file_name="data_insights.txt",
                    mime="text/plain",
                    use_container_width=True
                )
                
                # Full report
                full_report = f"""DATA ANALYSIS REPORT
{'='*50}

DATASET OVERVIEW:
- Total Rows: {len(df)}
- Total Columns: {len(df.columns)}
- Columns: {', '.join(df.columns)}

STATISTICAL SUMMARY:
{df.describe().to_string() if numeric_cols else 'No numeric columns'}

AI INSIGHTS:
{st.session_state.insights}
"""
                
                st.download_button(
                    label="📋 Download Full Report",
                    data=full_report,
                    file_name="full_analysis_report.txt",
                    mime="text/plain",
                    use_container_width=True
                )

else:
    # Welcome screen
    st.info("👈 Upload a CSV or Excel file to get started!")
    
    st.subheader("✨ Features")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **📊 Data Overview**
        - Automatic statistics
        - Data quality check
        - Column analysis
        - Missing value detection
        """)
    
    with col2:
        st.markdown("""
        **📈 Visualizations**
        - Interactive charts
        - Multiple chart types
        - Customizable views
        - Export charts
        """)
    
    with col3:
        st.markdown("""
        **🤖 AI Insights**
        - Pattern detection
        - Trend analysis
        - Recommendations
        - Q&A about data
        """)
    
    st.divider()
    
    st.subheader("🎯 Perfect For:")
    st.markdown("""
    - **Business Analysts:** Quick data exploration
    - **Marketers:** Campaign analysis
    - **Sales Teams:** Performance tracking
    - **Researchers:** Dataset overview
    - **Managers:** Decision support
    """)