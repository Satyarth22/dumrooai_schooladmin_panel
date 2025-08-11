import pandas as pd
from typing import Dict, Any, Optional
from datetime import datetime, timedelta
import re
from langchain.llms import OpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
import os

class QueryParser:
    """Converts natural language queries to Pandas filtering operations"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.llm = None
        self.chain = None
        self.memory = ConversationBufferMemory(return_messages=True)
        if self.api_key:
            self._setup_llm()
    
    def _setup_llm(self):
        """Setup LangChain with OpenAI"""
        try:
            self.llm = OpenAI(
                temperature=0,
                openai_api_key=self.api_key,
                model_name="gpt-3.5-turbo-instruct"
            )
            prompt_template = PromptTemplate(
                input_variables=["query", "columns", "context"],
                template="""
You are an AI assistant that converts natural language queries about student data into Python pandas filtering code.

Available columns: {columns}

Previous conversation context: {context}

User query: {query}

Convert this query into Python pandas filtering code. Return ONLY the pandas filtering logic as a string that can be executed.
The code should filter a DataFrame called 'df' and return the filtered DataFrame.

Examples:
- "students who haven't submitted homework" → "df[df['submission_status'] == 'Not Submitted']"
- "Grade 8 students" → "df[df['class'] == 'Grade 8']"
- "high performing students" → "df[df['quiz_score'] >= 90]"
- "last week's data" → "df[df['quiz_date'] >= (datetime.now() - timedelta(days=7))]"

Return only the pandas code, no explanations.
"""
            )
            self.chain = LLMChain(llm=self.llm, prompt=prompt_template, memory=self.memory)
        except Exception as e:
            print(f"Error setting up LLM: {str(e)}")
            self.llm = None
            self.chain = None
    
    def parse_query(self, query: str, df: pd.DataFrame) -> pd.DataFrame:
        """Parse natural language query and return filtered DataFrame"""
        if not query.strip():
            return df
        
        # Try AI parsing first, fallback to rule-based
        try:
            if self.chain:
                return self._ai_parse_query(query, df)
            else:
                return self._rule_based_parse_query(query, df)
        except Exception as e:
            print(f"Error parsing query: {str(e)}")
            return self._rule_based_parse_query(query, df)
    
    def _ai_parse_query(self, query: str, df: pd.DataFrame) -> pd.DataFrame:
        """Use AI to parse the query"""
        try:
            columns = list(df.columns)
            context = self.memory.buffer if hasattr(self.memory, 'buffer') else ""
            
            response = self.chain.run({
                "query": query,
                "columns": columns,
                "context": context
            })
            
            # Clean the response and execute the pandas code
            pandas_code = response.strip()
            if pandas_code.startswith('```python'):
                pandas_code = pandas_code[9:]
            if pandas_code.endswith('```'):
                pandas_code = pandas_code[:-3]
            
            pandas_code = pandas_code.strip()
            
            # Execute the pandas filtering code
            local_vars = {'df': df, 'datetime': datetime, 'timedelta': timedelta}
            exec(f"result = {pandas_code}", local_vars)
            
            return local_vars['result']
            
        except Exception as e:
            print(f"AI parsing failed: {str(e)}")
            return self._rule_based_parse_query(query, df)
    
    def _rule_based_parse_query(self, query: str, df: pd.DataFrame) -> pd.DataFrame:
        """Rule-based parsing for common queries"""
        query_lower = query.lower()
        
        # Initialize result as the full DataFrame
        result = df.copy()
        
        # Check for submission status queries
        if any(word in query_lower for word in ['not submitted', 'haven\'t submitted', 'missing', 'pending']):
            result = result[result['submission_status'] == 'Not Submitted']
        
        if any(word in query_lower for word in ['submitted', 'completed', 'done']):
            result = result[result['submission_status'] == 'Submitted']
        
        # Check for class/grade queries
        for grade in ['grade 8', 'grade 9', 'grade 10', 'grade 11', 'grade 12']:
            if grade in query_lower:
                result = result[result['class'].str.lower() == grade]
        
        # Check for region queries
        regions = ['northeast', 'southwest', 'northwest', 'southeast', 'central']
        for region in regions:
            if region in query_lower:
                result = result[result['region'].str.lower() == region]
        
        # Check for score-based queries
        if any(word in query_lower for word in ['high', 'good', 'excellent', 'top']):
            result = result[result['quiz_score'] >= 90]
        
        if any(word in query_lower for word in ['low', 'poor', 'failing']):
            result = result[result['quiz_score'] < 70]
        
        if any(word in query_lower for word in ['average', 'medium']):
            result = result[(result['quiz_score'] >= 70) & (result['quiz_score'] < 90)]
        
        # Check for date-based queries
        if any(word in query_lower for word in ['last week', 'previous week']):
            week_ago = datetime.now() - timedelta(days=7)
            result = result[result['quiz_date'] >= week_ago]
        
        if any(word in query_lower for word in ['this week', 'current week']):
            week_ago = datetime.now() - timedelta(days=7)
            result = result[result['quiz_date'] >= week_ago]
        
        if any(word in query_lower for word in ['next week', 'upcoming']):
            next_week = datetime.now() + timedelta(days=7)
            result = result[result['quiz_date'] >= next_week]
        
        # Check for specific score ranges
        score_match = re.search(r'(\d+)\+', query_lower)
        if score_match:
            min_score = int(score_match.group(1))
            result = result[result['quiz_score'] >= min_score]
        
        score_match = re.search(r'below (\d+)', query_lower)
        if score_match:
            max_score = int(score_match.group(1))
            result = result[result['quiz_score'] < max_score]
        
        return result
    
    def get_query_suggestions(self) -> list:
        """Get example queries for users"""
        return [
            "Which students haven't submitted their homework yet?",
            "Show me performance data for Grade 8 from last week",
            "List all upcoming quizzes scheduled for next week",
            "Show me high-performing students (90+ score)",
            "Which students are from the Northeast region?",
            "Show me students with low quiz scores",
            "List all Grade 10 students",
            "Show me submitted assignments from this week"
        ]
    
    def is_api_available(self) -> bool:
        """Check if OpenAI API is available"""
        return self.chain is not None
    
    def clear_memory(self):
        """Clear conversation memory"""
        self.memory.clear()
