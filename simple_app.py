from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
    <head>
        <title>Email Summarizer</title>
        <style>
            body { 
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                font-family: Arial, sans-serif;
                margin: 0;
                padding: 50px;
                text-align: center;
            }
            .card {
                background: white;
                padding: 40px;
                border-radius: 15px;
                max-width: 500px;
                margin: 0 auto;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            }
            .btn {
                background: #007bff;
                color: white;
                padding: 15px 30px;
                border: none;
                border-radius: 5px;
                text-decoration: none;
                margin: 10px;
                display: inline-block;
                font-size: 16px;
            }
            .btn:hover { background: #0056b3; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🚀 Email Summarizer</h1>
            <p>AI-Powered Email Management</p>
            <a href="/login" class="btn">Login</a>
            <a href="/signup" class="btn">Sign Up</a>
        </div>
    </body>
    </html>
    '''

@app.route('/login')
def login():
    return '''
    <html>
    <head><title>Login</title></head>
    <body style="font-family: Arial; padding: 50px; text-align: center;">
        <h1>Login Page</h1>
        <p>Login functionality would be here</p>
        <a href="/" style="color: blue;">← Back to Home</a>
    </body>
    </html>
    '''

@app.route('/signup')
def signup():
    return '''
    <html>
    <head><title>Sign Up</title></head>
    <body style="font-family: Arial; padding: 50px; text-align: center;">
        <h1>Sign Up Page</h1>
        <p>Sign up functionality would be here</p>
        <a href="/" style="color: blue;">← Back to Home</a>
    </body>
    </html>
    '''

if __name__ == '__main__':
    print("Starting Simple Email Summarizer...")
    app.run(debug=True, port=5001)