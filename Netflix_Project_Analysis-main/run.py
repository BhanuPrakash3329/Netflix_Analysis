import os
import sys

# Add the project root directory to the Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_root)

# Run the main application
from app.main import app

if __name__ == '__main__':
    app.run_server(debug=True) 