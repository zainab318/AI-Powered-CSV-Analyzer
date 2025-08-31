import pandas as pd
import numpy as np

class DataAnalyzer:
    """Performs analysis on DataFrames."""

    @staticmethod
    def analyze_data(df, query: str):
        """
        Perform intelligent analysis based on the query.
        """
        try:
            query_lower = query.lower()
            
            # Basic statistics queries
            if any(word in query_lower for word in ['statistics', 'stats', 'summary', 'describe']):
                numeric_cols = df.select_dtypes(include=[np.number]).columns
                if len(numeric_cols) > 0:
                    return f"**Statistical Summary:**\n{df[numeric_cols].describe().to_string()}"
                else:
                    return "No numeric columns found for statistical analysis."
            
            # Column-specific queries
            elif any(word in query_lower for word in ['column', 'columns']):
                return f"**Columns in your dataset:**\n{', '.join(df.columns.tolist())}"
            
            # Missing data queries
            elif any(word in query_lower for word in ['missing', 'null', 'na']):
                missing_data = df.isnull().sum()
                if missing_data.sum() > 0:
                    return f"**Missing Data Analysis:**\n{missing_data[missing_data > 0].to_string()}"
                else:
                    return "✅ No missing data found in your dataset!"
            
            # Data types queries
            elif any(word in query_lower for word in ['types', 'dtype', 'datatype']):
                return f"**Data Types:**\n{df.dtypes.to_string()}"
            
            # Shape/size queries
            elif any(word in query_lower for word in ['shape', 'size', 'rows', 'columns']):
                return f"**Dataset Dimensions:** {df.shape[0]} rows × {df.shape[1]} columns"
            
            # Unique values queries
            elif any(word in query_lower for word in ['unique', 'distinct', 'values']):
                categorical_cols = df.select_dtypes(include=['object', 'category']).columns
                if len(categorical_cols) > 0:
                    result = "**Unique Values in Categorical Columns:**\n"
                    for col in categorical_cols[:3]:  # Limit to first 3 columns
                        unique_count = df[col].nunique()
                        result += f"\n{col}: {unique_count} unique values"
                        if unique_count <= 10:
                            result += f" ({', '.join(df[col].unique().astype(str))})"
                    return result
                else:
                    return "No categorical columns found for unique value analysis."
            
            # Default response for unrecognized queries
            else:
                return f"**Basic Analysis for '{query}':**\n" + \
                       f"Dataset has {df.shape[0]} rows and {df.shape[1]} columns.\n" + \
                       f"Columns: {', '.join(df.columns.tolist())}\n\n" + \
                       "💡 **Try asking about:** statistics, missing data, data types, unique values, or specific columns!"
                
        except Exception as e:
            return f"❌ **Analysis Error**: {str(e)}\n\nPlease try a different type of question."
