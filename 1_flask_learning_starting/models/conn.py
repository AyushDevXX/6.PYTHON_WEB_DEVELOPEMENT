import logging
from flask_sqlalchemy import SQLAlchemy
from flask import Flask

# Initialize the database object
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    # Set up logging to show messages in the console
    logging.basicConfig(level=logging.INFO)  # Log level set karo INFO

    try:
        # MySQL Database URI (replace with your MySQL credentials)
        app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:ayush%402002dyn%40mite@localhost/mydatabase'
        app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Modification tracking disable karo

        db.init_app(app)  # Flask app ko database ke saath initialize karo

        # Database connection successful message
        app.logger.info("Database connection successful.")  # Agar connection successful hai to ye log hoga
    except Exception as e:
        app.logger.error(f"Error connecting to the database: {str(e)}")  # Agar koi error hai to ye log hoga

    return app, db


