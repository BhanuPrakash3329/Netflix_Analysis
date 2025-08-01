# Netflix Content Analysis Dashboard

This project is an interactive dashboard that analyzes and visualizes Netflix content data, providing insights into content distribution, trends, and patterns.

## Project Structure

```
Netflix project/
├── app/
│   └── main.py              # Main Dash application
├── data/
│   ├── netflix1.csv         # Raw Netflix dataset
│   └── netflix_cleaned.csv  # Preprocessed dataset
├── src/
│   ├── data_loader.py       # Data loading utilities
│   ├── preprocess.py        # Data preprocessing functions
│   ├── visualizer.py        # Visualization components
│   └── model.py             # (Future) ML model components
├── run.py                   # Application entry point
└── requirements.txt         # Project dependencies
```

## Features

The dashboard includes the following visualizations:
1. Content Type Distribution (Movies vs TV Shows)
2. Rating Distribution
3. Release Year Trends
4. Top Genres
5. Monthly Content Additions
6. Duration Distribution

## Data Processing Workflow

1. **Data Loading**
   - Loads Netflix content data from CSV files
   - Handles both raw and preprocessed data
   - Includes error handling for missing data

2. **Data Preprocessing**
   - Cleans and transforms raw data
   - Extracts relevant features
   - Handles missing values and data type conversions

3. **Visualization**
   - Creates interactive charts using Plotly
   - Implements responsive design using Dash Bootstrap
   - Provides real-time updates and interactions

## Technologies Used

- **Python**: Core programming language
- **Dash**: Web application framework
- **Plotly**: Interactive visualization library
- **Pandas**: Data manipulation and analysis
- **Bootstrap**: UI styling and layout

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Netflix-project
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the dashboard:
```bash
python run.py
```

2. Open your web browser and navigate to:
```
http://127.0.0.1:8050
```

## Data Sources

The project uses Netflix content data including:
- Show titles and types
- Release years
- Ratings
- Genres
- Duration
- Addition dates

## Future Enhancements

1. Add more interactive features
2. Implement content recommendation system
3. Add user authentication
4. Include more detailed content analysis
5. Add export functionality for visualizations

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is licensed under the MIT License - see the LICENSE file for details.
