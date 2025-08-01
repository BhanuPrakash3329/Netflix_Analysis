import pandas as pd
import numpy as np
from datetime import datetime

class NetflixPreprocessor:
    def __init__(self):
        pass
    
    def clean_dates(self, df):
        """Clean and standardize date columns"""
        if 'date_added' in df.columns:
            df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
        return df
    
    def handle_missing_values(self, df):
        """Handle missing values in the dataset"""
        # Fill missing values in categorical columns with 'Unknown'
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            df[col] = df[col].fillna('Unknown')
        
        # Fill missing values in numerical columns with median
        numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns
        for col in numerical_cols:
            df[col] = df[col].fillna(df[col].median())
        
        return df
    
    def extract_features(self, df):
        """Extract additional features from existing columns"""
        if 'date_added' in df.columns:
            df['year_added'] = df['date_added'].dt.year
            df['month_added'] = df['date_added'].dt.month
        
        if 'duration' in df.columns:
            # Extract numerical duration and unit
            df['duration_value'] = df['duration'].str.extract('(\d+)').astype(float)
            df['duration_unit'] = df['duration'].str.extract('([a-zA-Z]+)')
        
        return df
    
    def preprocess(self, df):
        """Main preprocessing pipeline"""
        if df is None:
            return None
        
        df = self.clean_dates(df)
        df = self.handle_missing_values(df)
        df = self.extract_features(df)
        
        return df
