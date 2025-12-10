from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Email Summarizer Test</title>
        <style>
            body { 
                font-family: Arial, sans-serif; 
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                margin: 0;
            }
            .container {
                background: white;
                padding: 40px;
                border-radius: 15px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
                text-align: center;
            }
            .btn {
                background: #007bff;
                color: white;
                padding: 12px 24px;
                border: none;
                border-radius: 5px;
                text-decoration: none;
                margin: 10px;
                display: inline-block;
            }
            .btn:hover { background: #0056b3; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Email Summarizer</h1>
            <p>Frontend is working!</p>
            <a href="/login" class="btn">Login</a>
            <a href="/signup" class="btn">Sign Up</a>
        </div>
    </body>
    </html>
    '''

@app.route('/login')
def login():
    return '''
    <h1>Login Page</h1>
    <p>This would be the login form</p>
    <a href="/">Back to Home</a>
    '''

@app.route('/signup')
def signup():
    return '''
    <h1>Sign Up Page</h1>
    <p>This would be the signup form</p>
    <a href="/">Back to Home</a>
    '''

if __name__ == '__main__':
    print("Starting Email Summarizer Frontend Test...")
    app.run(debug=True, port=5000)