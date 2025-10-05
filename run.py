# run.py
from app import create_app  # Import from the 'app' package

app = create_app()  # Don't forget the parentheses to call the function

if __name__ == '__main__':
    app.run(debug=True)