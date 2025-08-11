import pandas as pd
from typing import Optional
import os

class DataLoader:
    """Handles loading and basic operations on student data"""
    
    def __init__(self, csv_path: str = "students.csv"):
        self.csv_path = csv_path
        self.data = None
        self.load_data()
    
    def load_data(self) -> pd.DataFrame:
        """Load student data from CSV file"""
        try:
            if not os.path.exists(self.csv_path):
                raise FileNotFoundError(f"CSV file not found: {self.csv_path}")
            
            # Load the CSV file
            self.data = pd.read_csv(self.csv_path)
            
            # Convert quiz_date to datetime
            self.data['quiz_date'] = pd.to_datetime(self.data['quiz_date'])
            
            # Convert quiz_score to numeric, handling any non-numeric values
            self.data['quiz_score'] = pd.to_numeric(self.data['quiz_score'], errors='coerce').fillna(0)
            
            print(f"Successfully loaded {len(self.data)} student records")
            return self.data
            
        except Exception as e:
            print(f"Error loading data: {str(e)}")
            # Create sample data if file doesn't exist
            self._create_sample_data()
            return self.data
    
    def _create_sample_data(self):
        """Create sample data if CSV file is not available"""
        sample_data = {
            'student_name': ['Alice Johnson', 'Bob Smith', 'Carol Davis', 'David Wilson', 'Emma Brown'],
            'class': ['Grade 8', 'Grade 8', 'Grade 9', 'Grade 9', 'Grade 10'],
            'submission_status': ['Submitted', 'Not Submitted', 'Submitted', 'Not Submitted', 'Submitted'],
            'quiz_score': [85, 0, 92, 0, 78],
            'quiz_date': ['2024-01-15', '2024-01-15', '2024-01-16', '2024-01-16', '2024-01-17'],
            'region': ['Northeast', 'Northeast', 'Southwest', 'Southwest', 'Northwest']
        }
        self.data = pd.DataFrame(sample_data)
        self.data['quiz_date'] = pd.to_datetime(self.data['quiz_date'])
        print("Created sample data")
    
    def get_data(self) -> pd.DataFrame:
        """Get the loaded data"""
        return self.data.copy() if self.data is not None else pd.DataFrame()
    
    def get_unique_classes(self) -> list:
        """Get list of unique classes"""
        return sorted(self.data['class'].unique().tolist()) if self.data is not None else []
    
    def get_unique_regions(self) -> list:
        """Get list of unique regions"""
        return sorted(self.data['region'].unique().tolist()) if self.data is not None else []
    
    def get_data_info(self) -> dict:
        """Get basic information about the dataset"""
        if self.data is None:
            return {"error": "No data loaded"}
        
        return {
            "total_records": len(self.data),
            "classes": self.get_unique_classes(),
            "regions": self.get_unique_regions(),
            "date_range": {
                "earliest": self.data['quiz_date'].min().strftime('%Y-%m-%d'),
                "latest": self.data['quiz_date'].max().strftime('%Y-%m-%d')
            },
            "submission_stats": self.data['submission_status'].value_counts().to_dict(),
            "average_score": round(self.data['quiz_score'].mean(), 2)
        }
