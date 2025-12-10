import sqlite3
import os

# Delete the database file
if os.path.exists('email_app.db'):
    os.remove('email_app.db')
    print("Database cleared!")
else:
    print("No database found.")

# Recreate fresh database
from database import Database
db = Database()
print("Fresh database created!")