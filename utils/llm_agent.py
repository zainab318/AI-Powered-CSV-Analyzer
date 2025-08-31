from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os


class LLM_Agent:
    """AI agent for natural language queries on CSV data using Groq."""

    def __init__(self, model_name="llama3-8b-8192"):
        # Check if Groq API key is available
        self.api_key = os.getenv("GROQ_API_KEY")
        if self.api_key:
            try:
                self.llm = ChatGroq(model_name=model_name, groq_api_key=self.api_key)
                self.llm_available = True
            except Exception:
                self.llm_available = False
        else:
            self.llm_available = False

    def ask(self, df, query: str):
        """Ask AI about the dataset using Groq or fallback analysis."""
        if not self.llm_available:
            return self._fallback_analysis(df, query)
        
        try:
            # Enhanced prompt for better analysis
            prompt = ChatPromptTemplate.from_template(
                """You are an expert data analyst. The user asked: {query}

Here is a preview of the dataset:
{data}

Dataset Info:
- Shape: {shape}
- Columns: {columns}
- Data Types: {dtypes}

Please provide a comprehensive, well-structured analysis that includes:
1. **Direct Answer**: Answer the user's question clearly
2. **Key Insights**: Highlight the most important findings
3. **Recommendations**: Suggest what to explore next
4. **Data Quality Notes**: Mention any data issues you notice

Format your response in a clear, professional manner with bullet points and sections."""
            )

            # Get column types for better context
            dtypes_info = df.dtypes.to_dict()
            dtypes_str = ", ".join([f"{col}: {dtype}" for col, dtype in dtypes_info.items()])

            formatted_prompt = prompt.format(
                query=query,
                data=df.head(10).to_string(),
                shape=f"{df.shape[0]} rows × {df.shape[1]} columns",
                columns=", ".join(df.columns.tolist()),
                dtypes=dtypes_str
            )

            response = self.llm.invoke(formatted_prompt)
            return response.content
        except Exception as e:
            return self._fallback_analysis(df, query)

    def _fallback_analysis(self, df, query: str):
        """Provide intelligent analysis without LLM when API key is missing."""
        query_lower = query.lower()
        
        # Basic analysis based on query keywords
        if any(word in query_lower for word in ['salary', 'pay', 'compensation']):
            return self._analyze_salary(df)
        elif any(word in query_lower for word in ['department', 'team', 'division']):
            return self._analyze_departments(df)
        elif any(word in query_lower for word in ['experience', 'years', 'seniority']):
            return self._analyze_experience(df)
        elif any(word in query_lower for word in ['performance', 'rating', 'score']):
            return self._analyze_performance(df)
        elif any(word in query_lower for word in ['correlation', 'relationship', 'connection']):
            return self._analyze_correlations(df)
        elif any(word in query_lower for word in ['insights', 'findings', 'analysis']):
            return self._general_insights(df)
        else:
            return self._general_insights(df)

    def _analyze_salary(self, df):
        """Analyze salary data."""
        if 'Salary' not in df.columns:
            return "❌ Salary column not found in the dataset."
        
        salary_stats = df['Salary'].describe()
        dept_salary = df.groupby('Department')['Salary'].agg(['mean', 'min', 'max', 'count'])
        
        return f"""💰 **Salary Analysis**

**Overall Statistics:**
- Average Salary: ${salary_stats['mean']:,.0f}
- Minimum Salary: ${salary_stats['min']:,.0f}
- Maximum Salary: ${salary_stats['max']:,.0f}
- Standard Deviation: ${salary_stats['std']:,.0f}

**By Department:**
{dept_salary.to_string()}

💡 **Key Insights:**
• {df['Department'].value_counts().index[0]} has the highest average salary
• Salary range varies significantly across departments
• Consider experience level when analyzing salary differences"""

    def _analyze_departments(self, df):
        """Analyze department data."""
        if 'Department' not in df.columns:
            return "❌ Department column not found in the dataset."
        
        dept_counts = df['Department'].value_counts()
        dept_stats = df.groupby('Department').agg({
            'Salary': ['mean', 'count'],
            'Experience_Years': 'mean',
            'Performance_Rating': 'mean'
        }).round(2)
        
        return f"""🏢 **Department Analysis**

**Employee Distribution:**
{dept_counts.to_string()}

**Department Statistics:**
{dept_stats.to_string()}

💡 **Key Insights:**
• {dept_counts.index[0]} is the largest department with {dept_counts.iloc[0]} employees
• {dept_stats['Salary']['mean'].idxmax()} has the highest average salary
• {dept_stats['Performance_Rating']['mean'].idxmax()} has the best performance ratings"""

    def _analyze_experience(self, df):
        """Analyze experience data."""
        if 'Experience_Years' not in df.columns:
            return "❌ Experience_Years column not found in the dataset."
        
        exp_stats = df['Experience_Years'].describe()
        exp_salary = df.groupby('Experience_Years')['Salary'].mean()
        
        return f"""⏰ **Experience Analysis**

**Experience Statistics:**
- Average Experience: {exp_stats['mean']:.1f} years
- Range: {exp_stats['min']:.0f} - {exp_stats['max']:.0f} years
- Most Common: {exp_stats['50%']:.0f} years

**Salary vs Experience:**
{exp_salary.to_string()}

💡 **Key Insights:**
• Experience generally correlates with higher salaries
• Consider creating experience-based salary bands
• Look for high performers with low experience (potential for growth)"""

    def _analyze_performance(self, df):
        """Analyze performance data."""
        if 'Performance_Rating' not in df.columns:
            return "❌ Performance_Rating column not found in the dataset."
        
        perf_stats = df['Performance_Rating'].describe()
        dept_perf = df.groupby('Department')['Performance_Rating'].mean().sort_values(ascending=False)
        
        return f"""⭐ **Performance Analysis**

**Overall Performance:**
- Average Rating: {perf_stats['mean']:.2f}/5.0
- Range: {perf_stats['min']:.1f} - {perf_stats['max']:.1f}
- Top Performers: {len(df[df['Performance_Rating'] >= 4.5])} employees

**By Department:**
{dept_perf.to_string()}

💡 **Key Insights:**
• {dept_perf.index[0]} has the highest average performance
• {len(df[df['Performance_Rating'] < 3.5])} employees may need support
• Consider performance-based incentives"""

    def _analyze_correlations(self, df):
        """Analyze correlations between numeric columns."""
        numeric_cols = df.select_dtypes(include=['number']).columns
        if len(numeric_cols) < 2:
            return "❌ Need at least 2 numeric columns for correlation analysis."
        
        correlations = df[numeric_cols].corr()
        
        return f"""🔗 **Correlation Analysis**

**Correlation Matrix:**
{correlations.to_string()}

💡 **Key Insights:**
• Look for strong correlations (|r| > 0.7)
• Weak correlations (|r| < 0.3) suggest independent variables
• Use this to identify which factors influence each other"""

    def _general_insights(self, df):
        """Provide general insights about the dataset."""
        return f"""📊 **General Dataset Insights**

**Dataset Overview:**
- **Size**: {df.shape[0]} employees, {df.shape[1]} attributes
- **Departments**: {df['Department'].nunique()} different teams
- **Salary Range**: ${df['Salary'].min():,.0f} - ${df['Salary'].max():,.0f}
- **Experience Range**: {df['Experience_Years'].min()} - {df['Experience_Years'].max()} years

**Data Quality:**
- Missing Values: {df.isnull().sum().sum()} total missing entries
- Duplicate Rows: {df.duplicated().sum()} duplicates

💡 **Recommendations:**
• Analyze salary equity across departments
• Identify high-potential employees for development
• Consider performance-based compensation strategies
• Look for patterns in employee retention and satisfaction

🔧 **To enable AI-powered analysis, set your GROQ_API_KEY environment variable**"""
