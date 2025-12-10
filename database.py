import sqlite3
import hashlib
import json
from datetime import datetime

class Database:
    def __init__(self):
        self.init_db()
    
    def init_db(self):
        conn = sqlite3.connect('email_app.db')
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                app_password TEXT NOT NULL,
                theme TEXT DEFAULT 'light',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Summaries table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS summaries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                email_subject TEXT,
                email_sender TEXT,
                summary TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_user(self, name, email, password, app_password):
        conn = sqlite3.connect('email_app.db')
        cursor = conn.cursor()
        
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        try:
            cursor.execute('''
                INSERT INTO users (name, email, password, app_password)
                VALUES (?, ?, ?, ?)
            ''', (name, email, hashed_password, app_password))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()
    
    def verify_user(self, email, password):
        conn = sqlite3.connect('email_app.db')
        cursor = conn.cursor()
        
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        cursor.execute('''
            SELECT id, name, email, app_password, theme FROM users 
            WHERE email = ? AND password = ?
        ''', (email, hashed_password))
        
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return {
                'id': user[0],
                'name': user[1],
                'email': user[2],
                'app_password': user[3],
                'theme': user[4]
            }
        return None
    
    def save_summary(self, user_id, email_subject, email_sender, summary):
        conn = sqlite3.connect('email_app.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO summaries (user_id, email_subject, email_sender, summary)
            VALUES (?, ?, ?, ?)
        ''', (user_id, email_subject, email_sender, summary))
        
        conn.commit()
        conn.close()
    
    def get_user_summaries(self, user_id):
        conn = sqlite3.connect('email_app.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT email_subject, email_sender, summary, created_at 
            FROM summaries WHERE user_id = ? 
            ORDER BY created_at DESC
        ''', (user_id,))
        
        summaries = cursor.fetchall()
        conn.close()
        
        return [{'subject': s[0], 'sender': s[1], 'summary': s[2], 'date': s[3]} for s in summaries]
    
    def get_today_summaries_count(self, user_id):
        conn = sqlite3.connect('email_app.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT COUNT(*) FROM summaries 
            WHERE user_id = ? AND DATE(created_at) = DATE('now')
        ''', (user_id,))
        
        count = cursor.fetchone()[0]
        conn.close()
        return count
    
    def update_user_theme(self, user_id, theme):
        conn = sqlite3.connect('email_app.db')
        cursor = conn.cursor()
        
        cursor.execute('UPDATE users SET theme = ? WHERE id = ?', (theme, user_id))
        conn.commit()
        conn.close()