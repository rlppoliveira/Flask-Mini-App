#Before switching to SQLAlchemy, we can use the following code to connect to a SQLite database. However, since we are now using SQLAlchemy, we will not need this code.
#import sqlite3

#DB_NAME = "database.db"

#def get_connection():
#    conn = sqlite3.connect(DB_NAME)
#    conn.row_factory = sqlite3.Row
#    return conn

#We will use SQLAlchemy to manage our database connections and interactions. The following code initializes the SQLAlchemy object, which we will use to define our database models and perform database operations.
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
