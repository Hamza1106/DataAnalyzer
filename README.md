# 📊 AI-Powered Data Analysis Dashboard

Transform your raw data into actionable insights with AI-powered analytics and interactive visualizations.

![Dashboard Preview](screenshot.png)

## 🌟 Overview

An intelligent data analysis platform that combines automated statistical analysis, interactive visualizations, and AI-generated insights. Upload any CSV or Excel file and get instant business intelligence.

## ✨ Features

### 📈 Automated Analysis
- **Instant Statistics**: Automatic calculation of mean, median, mode, std deviation
- **Data Quality Check**: Missing values detection and data type validation
- **Column Profiling**: Unique values, null counts, and type information
- **Correlation Analysis**: Automatic correlation matrix for numeric columns

### 📊 Interactive Visualizations
- **Multiple Chart Types**:
  - Line Charts (time series, trends)
  - Bar Charts (comparisons, categories)
  - Scatter Plots (relationships, correlations)
  - Histograms (distributions)
  - Box Plots (statistical spread)
  - Pie Charts (proportions)
  
- **Customizable Views**:
  - Select X and Y axes
  - Choose grouping variables
  - Color coding by categories
  - Filter and slice data
  
- **Interactive Features**:
  - Zoom and pan
  - Hover tooltips
  - Export as PNG
  - Responsive design

### 🤖 AI-Powered Insights
- **Automatic Pattern Detection**: AI identifies trends, anomalies, and correlations
- **Business Recommendations**: Actionable insights based on data analysis
- **Data Quality Assessment**: Identifies issues and suggests improvements
- **Custom Q&A**: Ask natural language questions about your data
- **Trend Analysis**: Understands temporal patterns and seasonality

### 📥 Export & Sharing
- **Multiple Formats**: CSV, Excel, Text reports
- **Full Analysis Reports**: Combined statistics, visualizations, and insights
- **Insights Export**: Download AI-generated findings
- **Chart Export**: Save visualizations as images

## 🛠️ Tech Stack

- **Frontend**: Streamlit (Python web framework)
- **Data Processing**: Pandas (data manipulation)
- **Visualization**: Plotly (interactive charts)
- **AI Engine**: Google Gemini Pro (insights generation)
- **File Handling**: openpyxl (Excel support)

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Google Gemini API key

### Setup Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-data-dashboard.git
cd ai-data-dashboard
```

2. **Create virtual environment** (recommended)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure API Key**

Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your-gemini-api-key-here
```

Get your free API key from: https://makersuite.google.com/app/apikey

5. **Run the application**
```bash
streamlit run dashboard.py
```

The app will open in your browser at `http://localhost:8501`

## 🚀 Usage Guide

### Quick Start

1. **Upload Data**
   - Click "Browse files" in the sidebar
   - Select a CSV or Excel file
   - Or try the sample sales data

2. **Explore Overview**
   - View data preview (first 10 rows)
   - Check summary statistics
   - Review column information

3. **Create Visualizations**
   - Go to "Visualizations" tab
   - Select chart type
   - Choose columns for axes
   - Customize appearance

4. **Generate AI Insights**
   - Go to "AI Insights" tab
   - Click "Generate Insights"
   - Read AI analysis
   - Ask custom questions

5. **Export Results**
   - Go to "Export" tab
   - Download data as CSV/Excel
   - Download insights report
   - Save full analysis

### Supported File Formats

- **CSV** (.csv) - Comma-separated values
- **Excel** (.xlsx, .xls) - Microsoft Excel files

### File Requirements

- Maximum file size: 200 MB
- Must have column headers (first row)
- At least one numeric column for full features
- UTF-8 or standard encoding

## 💡 Use Cases

### Business Analytics
- Sales performance tracking
- Revenue trend analysis
- Customer behavior insights
- Market research analysis
- KPI monitoring

### Marketing
- Campaign performance analysis
- Customer segmentation
- ROI calculation
- A/B test results
- Social media metrics

### Financial Analysis
- Expense tracking
- Budget vs actual comparison
- Profitability analysis
- Cash flow visualization
- Investment portfolio review

### Research & Education
- Survey data analysis
- Experimental results
- Dataset exploration
- Statistical learning
- Hypothesis testing

### Operations
- Inventory analysis
- Supply chain metrics
- Quality control data
- Production efficiency
- Resource allocation

## 📊 Sample Data Format

### Sales Data Example
```csv
Date,Product,Sales,Region,Quantity
2024-01-01,Laptop,15000,North,10
2024-01-02,Phone,8000,South,15
2024-01-03,Tablet,12000,East,8
```

### Required Columns
- At least 2 columns (1 numeric recommended)
- Column names in first row
- No duplicate column names

### Optional Features
- Date columns (automatic time series detection)
- Category columns (for grouping and color coding)
- Multiple numeric columns (for correlations)

## 🎯 Key Features Explained

### AI Insights Generation

The AI analyzes your data and provides:

**1. Key Findings**
- Most important patterns
- Significant trends
- Notable outliers

**2. Data Quality Assessment**
- Missing value issues
- Data type problems
- Consistency checks

**3. Business Recommendations**
- Actionable next steps
- Optimization opportunities
- Risk indicators

**4. Statistical Patterns**
- Correlations between variables
- Distribution characteristics
- Seasonal patterns

**5. Custom Analysis**
- Answer specific questions
- Comparative analysis
- Predictive insights

### Visualization Options

**Line Charts**: Best for time series, trends over time
**Bar Charts**: Compare categories, show rankings
**Scatter Plots**: Explore relationships between two variables
**Histograms**: Understand data distribution
**Box Plots**: Identify outliers and spread
**Pie Charts**: Show proportions and percentages

## 🔧 Customization

### Modify Chart Appearance

Edit `dashboard.py` to customize:
```python
# Change color scheme
fig.update_traces(marker_color='rgb(158,202,225)')

# Adjust chart size
fig.update_layout(height=600)

# Customize labels
fig.update_xaxes(title_text="Custom X Label")
```

### Add New Chart Types
```python
# Add correlation heatmap
import plotly.figure_factory as ff
fig = ff.create_annotated_heatmap(
    z=df.corr().values,
    x=list(df.columns),
    y=list(df.columns)
)
```

### Customize AI Prompts

Modify insight generation in `dashboard.py`:
```python
prompt = f"""Your custom analysis prompt here...

Dataset: {data_summary}

Focus on: [specific aspects]
"""
```

## 🐛 Troubleshooting

### Common Issues

**Error: "No module named 'streamlit'"**
```bash
pip install streamlit
```

**Error: "API key not found"**
- Check `.env` file exists
- Verify `GEMINI_API_KEY` is set correctly
- Restart the application

**Charts not displaying**
```bash
pip install --upgrade plotly
```

**Excel file won't load**
```bash
pip install openpyxl
```

**Large file upload fails**
- Reduce file size (sample data)
- Increase Streamlit limits in `.streamlit/config.toml`:
```toml
[server]
maxUploadSize = 500
```

## 📈 Performance Tips

### For Large Datasets
1. Sample your data before upload
```python
df_sample = df.sample(n=10000)  # Random 10k rows
```

2. Use date filtering
```python
df_recent = df[df['date'] > '2024-01-01']
```

3. Select relevant columns only
```python
df_subset = df[['column1', 'column2', 'column3']]
```

### Optimize AI Analysis
- Focus on specific questions
- Use smaller data samples for insights
- Limit number of columns analyzed

## 🔒 Security & Privacy

- **Data Privacy**: All processing happens locally
- **No Data Storage**: Files are not saved on servers
- **API Key Security**: Store in `.env`, never commit to Git
- **Session-based**: Data cleared when browser closes

## 📝 Development Roadmap

### Planned Features
- [ ] Database connectivity (SQL, MongoDB)
- [ ] Advanced ML models (predictions)
- [ ] Real-time data streaming
- [ ] Collaborative sharing
- [ ] Custom report templates
- [ ] Automated scheduling
- [ ] API integration
- [ ] Multi-language support

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - feel free to use for personal or commercial projects.

## 👨‍💻 Author

**Hamza Akhtar**
- AI Developer & Data Analyst
- Email: hamzaqureshi0128@gmail.com

## 🙏 Acknowledgments

- Google Gemini AI for insights generation
- Plotly for interactive visualizations
- Streamlit for the web framework
- Pandas community for data tools


## 🌟 Show Your Support

If this project helped you, please ⭐ star the repository!

---

**Built with ❤️ using Python and AI**