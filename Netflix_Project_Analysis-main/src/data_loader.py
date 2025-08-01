import pandas as pd
import os

class NetflixDataLoader:
    def __init__(self, data_dir='data'):
        self.data_dir = data_dir
        self.raw_data_path = os.path.join(data_dir, 'netflix1.csv')
        self.cleaned_data_path = os.path.join(data_dir, 'netflix_cleaned.csv')
        
    def load_raw_data(self):
        """Load the raw Netflix dataset"""
        try:
            return pd.read_csv(self.raw_data_path)
        except Exception as e:
            print(f"Error loading raw data: {str(e)}")
            return None
    
    def load_cleaned_data(self):
        """Load the cleaned Netflix dataset"""
        try:
            return pd.read_csv(self.cleaned_data_path)
        except Exception as e:
            print(f"Error loading cleaned data: {str(e)}")
            return None
    
    def get_data_info(self, df):
        """Get basic information about the dataset"""
        if df is None:
            return None
        
        info = {
            'shape': df.shape,
            'columns': df.columns.tolist(),
            'missing_values': df.isnull().sum().to_dict(),
            'dtypes': df.dtypes.to_dict()
        }
        return info
