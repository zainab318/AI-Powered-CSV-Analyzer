# 📊 AI-Powered CSV Analyzer

A sophisticated web application that uses **LangChain** and **Groq AI** to provide intelligent analysis of CSV data. Upload any CSV file and get AI-powered insights, statistical analysis, and business recommendations.

## ✨ Features

- **🤖 AI-Powered Analysis**: Uses Groq's Llama 3 model for intelligent data insights
- **📊 Smart Data Detection**: Automatically identifies data types and suggests analysis approaches
- **💡 Intelligent Question Suggestions**: AI-generated questions based on your data structure
- **📈 Comprehensive Analytics**: Statistical summaries, correlations, and pattern recognition
- **🎯 Interactive Interface**: Beautiful Streamlit UI with real-time analysis
- **🔒 Privacy-Focused**: Uses Groq API (no data training, fast responses)

## 🖼️ Screenshots

### Main Dashboard
![Main Dashboard](images/main-dashboard.png)
*Upload your CSV and get instant AI-powered analysis suggestions*

### Data Preview & Analysis
![Data Preview](images/data-preview.png)
*Smart data detection and intelligent question suggestions*

### AI-Powered Insights
![AI Analysis](images/ai-analysis.png)
*Get comprehensive AI responses and business recommendations*

### Interactive Features
![Sidebar Features](images/sidebar-features.png)
*Quick stats, column types, and analysis tools*

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Groq API key ([Get one here](https://console.groq.com/))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/AI_CSV_langchain.git
   cd AI_CSV_langchain
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   .\venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the project root:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:8501`

## 📁 Project Structure

```
AI_CSV_langchain/
├── app.py                 # Main Streamlit application
├── utils/
│   ├── data_loader.py     # CSV loading utilities
│   ├── analysis.py        # Data analysis functions
│   └── llm_agent.py      # Groq AI integration
├── sample_employee_data.csv  # Sample data for testing
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables (not in git)
└── README.md            # This file
```

## 🎯 How to Use

### 1. **Upload Your CSV**
   - Click "📁 Upload your CSV file"
   - Select any CSV file from your computer
   - The app automatically detects data types and structure

### 2. **Get AI Suggestions**
   - View intelligent analysis suggestions based on your data
   - See recommended questions to ask
   - Get insights about data quality and patterns

### 3. **Ask Questions**
   - Use suggested questions for instant analysis
   - Ask custom questions in natural language
   - Get comprehensive AI-powered responses

### 4. **Explore Insights**
   - Statistical summaries and correlations
   - Pattern recognition and trends
   - Business recommendations and insights

## 🔧 Configuration

### Environment Variables
- `GROQ_API_KEY`: Your Groq API key for AI-powered analysis

### Model Settings
- Default model: `llama3-8b-8192` (fast and efficient)
- Can be customized in `utils/llm_agent.py`

## 📊 Sample Data

The project includes `sample_employee_data.csv` with 20 employee records including:
- Employee demographics
- Salary information
- Performance ratings
- Department data
- Experience levels

Perfect for testing all features of the application!

## 🛠️ Customization

### Adding New Analysis Types
- Extend `utils/analysis.py` with new analysis functions
- Add new question patterns in `utils/llm_agent.py`

### Modifying the UI
- Customize the Streamlit interface in `app.py`
- Add new visualization components
- Modify the layout and styling

## 🔒 Security & Privacy

- **No data storage**: CSV files are processed in memory
- **Secure API calls**: Uses environment variables for sensitive data
- **Privacy-focused**: Groq API doesn't train on your data
- **Local processing**: Core analysis happens on your machine

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request



## 🙏 Acknowledgments

- **Streamlit** for the beautiful web interface
- **LangChain** for AI integration framework
- **Groq** for fast, privacy-focused AI models
- **Pandas** for powerful data manipulation

## 📞 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check the documentation
- Review the sample data and examples

---

**Made with ❤️ for data enthusiasts and AI practitioners**
