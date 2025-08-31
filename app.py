import streamlit as st
import pandas as pd
from utils.data_loader import DataLoader
from utils.analysis import DataAnalyzer
from utils.llm_agent import LLM_Agent
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Check if GROQ_API_KEY is loaded
groq_api_key = os.getenv("GROQ_API_KEY")
if groq_api_key:
    st.success("✅ Groq API Key loaded successfully!")
else:
    st.warning("🔑 No GROQ_API_KEY found in .env file")


def get_analysis_suggestions(df):
    """Generate intelligent analysis suggestions based on the data."""
    suggestions = []
    
    # Basic data insights
    suggestions.append(f"📊 **Data Overview**: Your dataset has {df.shape[0]} rows and {df.shape[1]} columns")
    
    # Column type analysis
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    if numeric_cols:
        suggestions.append(f"🔢 **Numeric Columns**: {', '.join(numeric_cols)} - Great for statistical analysis!")
    if categorical_cols:
        suggestions.append(f"📝 **Categorical Columns**: {', '.join(categorical_cols)} - Perfect for grouping and patterns!")
    
    # Specific suggestions based on data
    if len(df.columns) >= 3:
        suggestions.append("💡 **Try asking**: 'What are the top 5 values in [column_name]?'")
        suggestions.append("💡 **Try asking**: 'Show me the correlation between [column1] and [column2]'")
    
    if len(df) > 100:
        suggestions.append("📈 **Large Dataset**: Consider asking about trends, outliers, or summary statistics")
    
    return suggestions


def get_smart_questions(df):
    """Generate smart questions based on the data structure."""
    questions = []
    
    # Basic questions
    questions.append("What are the main insights from this dataset?")
    questions.append("Show me a summary of all numeric columns")
    
    # Column-specific questions
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    if numeric_cols:
        questions.append(f"What are the statistics for {numeric_cols[0]}?")
        if len(numeric_cols) > 1:
            questions.append(f"Are there correlations between {numeric_cols[0]} and {numeric_cols[1]}?")
    
    if categorical_cols:
        questions.append(f"What are the unique values in {categorical_cols[0]}?")
        if len(categorical_cols) > 1:
            questions.append(f"Show me the relationship between {categorical_cols[0]} and {categorical_cols[1]}")
    
    # Advanced questions
    questions.append("Are there any outliers in the data?")
    questions.append("What patterns can you identify?")
    
    return questions


def main():
    st.set_page_config(page_title="AI CSV Analyzer", page_icon="📊", layout="wide")
    
    st.title("📊 AI-Powered CSV Analyzer")
    st.markdown("---")
    
    # Sidebar for better organization
    with st.sidebar:
        st.header("🔧 Analysis Tools")
        st.markdown("Upload your CSV and let AI guide you through the best analysis!")
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        uploaded_file = st.file_uploader("📁 Upload your CSV file", type=["csv"])
        
        if uploaded_file is not None:
            try:
                df = DataLoader.load_csv(uploaded_file)
                
                # Data preview
                st.subheader("📂 Data Preview")
                st.dataframe(df.head(10), use_container_width=True)
                
                # File info
                st.info(f"✅ **File loaded successfully!** {df.shape[0]} rows × {df.shape[1]} columns")
                
                # Analysis suggestions
                st.subheader("💡 AI Analysis Suggestions")
                suggestions = get_analysis_suggestions(df)
                for suggestion in suggestions:
                    st.write(suggestion)
                
                # Smart questions
                st.subheader("🤖 Suggested Questions")
                smart_questions = get_smart_questions(df)
                
                # Create clickable question buttons
                for i, question in enumerate(smart_questions):
                    if st.button(f"Q{i+1}: {question[:50]}...", key=f"q_{i}"):
                        st.session_state.selected_question = question
                
                # Custom query input
                st.subheader("❓ Ask Your Own Question")
                custom_query = st.text_input(
                    "What would you like to know about your data?",
                    placeholder="e.g., What are the trends in this data?",
                    key="custom_query"
                )
                
                # Process queries
                if st.button("🚀 Analyze Data", type="primary") or 'selected_question' in st.session_state:
                    query_to_analyze = st.session_state.get('selected_question', custom_query)
                    
                    if query_to_analyze:
                        with st.spinner("🤖 AI is analyzing your data..."):
                            # Get AI response
                            agent = LLM_Agent()
                            ai_response = agent.ask(df, query_to_analyze)
                            
                            # Display results
                            st.subheader("🎯 Analysis Results")
                            st.markdown(f"**Question:** {query_to_analyze}")
                            st.markdown("---")
                            st.markdown(ai_response)
                            
                            # Clear the selected question
                            if 'selected_question' in st.session_state:
                                del st.session_state.selected_question
                    else:
                        st.warning("Please enter a question or select a suggested question.")
                
            except Exception as e:
                st.error(f"❌ Error loading file: {str(e)}")
    
    with col2:
        st.subheader("📋 Quick Stats")
        if 'df' in locals():
            st.metric("Total Rows", df.shape[0])
            st.metric("Total Columns", df.shape[1])
            st.metric("Memory Usage", f"{df.memory_usage(deep=True).sum() / 1024:.1f} KB")
            
            # Column types
            st.subheader("🔍 Column Types")
            type_counts = df.dtypes.value_counts()
            for dtype, count in type_counts.items():
                st.write(f"{dtype}: {count}")
        
        st.markdown("---")
        st.markdown("**💡 Tips:**")
        st.markdown("• Click suggested questions for instant analysis")
        st.markdown("• Ask specific questions about columns")
        st.markdown("• Request correlations and patterns")
        st.markdown("• Look for outliers and trends")


if __name__ == "__main__":
    main()
