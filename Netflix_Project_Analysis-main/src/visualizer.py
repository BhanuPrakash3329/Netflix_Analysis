import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

class NetflixVisualizer:
    def __init__(self):
        pass
    
    def create_content_type_distribution(self, df):
        """Create pie chart for content type distribution"""
        try:
            type_counts = df['type'].value_counts()
            fig = px.pie(df, 
                        names='type',
                        title='Distribution of Content Types')
            return fig
        except Exception as e:
            print(f"Error in content type distribution: {str(e)}")
            return self._create_empty_figure("Error: Content Type Distribution")
    
    def create_release_year_trend(self, df):
        """Create line chart for content release trend over years"""
        try:
            yearly_counts = df.groupby('release_year').size().reset_index(name='count')
            fig = px.line(yearly_counts, 
                         x='release_year', 
                         y='count',
                         title='Content Release Trend Over Years')
            return fig
        except Exception as e:
            print(f"Error in release year trend: {str(e)}")
            return self._create_empty_figure("Error: Release Year Trend")
    
    def create_rating_distribution(self, df):
        """Create bar chart for rating distribution"""
        try:
            rating_counts = df['rating'].value_counts().reset_index()
            rating_counts.columns = ['rating', 'count']
            fig = px.bar(rating_counts, 
                        x='rating', 
                        y='count',
                        title='Distribution of Content Ratings')
            return fig
        except Exception as e:
            print(f"Error in rating distribution: {str(e)}")
            return self._create_empty_figure("Error: Rating Distribution")
    
    def create_top_genres(self, df, top_n=10):
        """Create bar chart for top genres"""
        try:
            # Split genres and count occurrences
            all_genres = df['listed_in'].str.split(',').explode()
            genre_counts = all_genres.value_counts().head(top_n).reset_index()
            genre_counts.columns = ['genre', 'count']
            
            fig = px.bar(genre_counts, 
                        x='genre', 
                        y='count',
                        title=f'Top {top_n} Genres')
            return fig
        except Exception as e:
            print(f"Error in top genres: {str(e)}")
            return self._create_empty_figure("Error: Top Genres")
    
    def create_monthly_additions(self, df):
        """Create line chart for content additions by month"""
        try:
            monthly_counts = df.groupby('month_added').size().reset_index(name='count')
            fig = px.line(monthly_counts, 
                         x='month_added', 
                         y='count',
                         title='Content Additions by Month')
            return fig
        except Exception as e:
            print(f"Error in monthly additions: {str(e)}")
            return self._create_empty_figure("Error: Monthly Additions")
    
    def create_duration_distribution(self, df, content_type='Movie'):
        """Create histogram for duration distribution"""
        try:
            filtered_df = df[df['type'] == content_type]
            fig = px.histogram(filtered_df, 
                             x='duration_cleaned',
                             title=f'Duration Distribution for {content_type}s')
            return fig
        except Exception as e:
            print(f"Error in duration distribution: {str(e)}")
            return self._create_empty_figure("Error: Duration Distribution")
    
    def _create_empty_figure(self, title):
        """Create an empty figure with an error message"""
        fig = go.Figure()
        fig.add_annotation(
            text=title,
            xref="paper",
            yref="paper",
            x=0.5,
            y=0.5,
            showarrow=False
        )
        return fig
