from flask import Flask, render_template, jsonify, request, session, redirect, url_for
from email_fetcher import EmailFetcher
from summarizer import EmailSummarizer
from simple_summarizer import SimpleSummarizer
from database import Database
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'
db = Database()

@app.route('/')
def index():
    return '''<!DOCTYPE html>
<html>
<head>
    <title>Email Summarizer - AI-Powered Email Management</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body { 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            min-height: 100vh; 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        .hero-card { 
            background: rgba(255,255,255,0.95); 
            backdrop-filter: blur(15px); 
            border-radius: 20px; 
            box-shadow: 0 20px 40px rgba(0,0,0,0.1); 
            border: 1px solid rgba(255,255,255,0.2);
        }
        .btn-custom { 
            padding: 12px 30px; 
            border-radius: 50px; 
            font-weight: 600; 
            text-transform: uppercase; 
            letter-spacing: 1px; 
            transition: all 0.3s ease;
        }
        .btn-login { 
            background: linear-gradient(45deg, #667eea, #764ba2); 
            border: none; 
            color: white;
        }
        .btn-signup { 
            background: linear-gradient(45deg, #28a745, #20c997); 
            border: none; 
            color: white;
        }
        .btn-custom:hover { 
            transform: translateY(-2px); 
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
        }
        .feature-icon { 
            font-size: 3rem; 
            background: linear-gradient(45deg, #667eea, #764ba2); 
            -webkit-background-clip: text; 
            -webkit-text-fill-color: transparent; 
            background-clip: text;
        }
        .pulse { 
            animation: pulse 2s infinite;
        }
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); }
        }
    </style>
</head>
<body>
    <div class="container d-flex justify-content-center align-items-center min-vh-100">
        <div class="col-lg-8">
            <div class="card hero-card">
                <div class="card-body p-5">
                    <div class="text-center mb-5">
                        <div class="pulse mb-4">
                            <i class="fas fa-envelope-open-text feature-icon"></i>
                        </div>
                        <h1 class="display-4 fw-bold mb-3" style="background: linear-gradient(45deg, #667eea, #764ba2); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">
                            Email Summarizer
                        </h1>
                        <p class="lead text-muted mb-4">AI-Powered Email Management & Summarization</p>
                        <p class="text-muted">Transform your inbox with intelligent email summaries powered by advanced AI</p>
                    </div>
                    
                    <div class="row text-center mb-5">
                        <div class="col-md-4 mb-3">
                            <i class="fas fa-robot feature-icon mb-3"></i>
                            <h5>AI Summaries</h5>
                            <p class="text-muted small">Get instant, intelligent email summaries</p>
                        </div>
                        <div class="col-md-4 mb-3">
                            <i class="fas fa-chart-line feature-icon mb-3"></i>
                            <h5>Analytics</h5>
                            <p class="text-muted small">Track your email productivity</p>
                        </div>
                        <div class="col-md-4 mb-3">
                            <i class="fas fa-shield-alt feature-icon mb-3"></i>
                            <h5>Secure</h5>
                            <p class="text-muted small">Your data is safe and encrypted</p>
                        </div>
                    </div>
                    
                    <div class="text-center">
                        <div class="d-grid gap-3 d-md-flex justify-content-md-center">
                            <a href="/login" class="btn btn-login btn-custom btn-lg">
                                <i class="fas fa-sign-in-alt me-2"></i>Login
                            </a>
                            <a href="/signup" class="btn btn-signup btn-custom btn-lg">
                                <i class="fas fa-user-plus me-2"></i>Sign Up
                            </a>
                        </div>
                        <p class="text-muted mt-4 small">
                            <i class="fas fa-info-circle me-1"></i>
                            New users get instant access to AI-powered email summaries
                        </p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''

@app.route('/test')
def test():
    return "Flask is working! Templates might have issues."

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        user = db.verify_user(email, password)
        if user:
            session['user_id'] = user['id']
            session['name'] = user['name']
            session['email'] = user['email']
            session['app_password'] = user['app_password']
            session['theme'] = user['theme']
            return '''<!DOCTYPE html>
<html>
<head>
    <title>Login Success</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body { background: linear-gradient(135deg, #28a745 0%, #20c997 100%); min-height: 100vh; }
        .success-card { background: rgba(255,255,255,0.95); backdrop-filter: blur(10px); border-radius: 15px; box-shadow: 0 15px 35px rgba(0,0,0,0.1); }
    </style>
</head>
<body>
    <div class="container d-flex justify-content-center align-items-center min-vh-100">
        <div class="col-md-6">
            <div class="card success-card">
                <div class="card-body p-5 text-center">
                    <i class="fas fa-check-circle fa-5x text-success mb-4"></i>
                    <h1 class="fw-bold text-success mb-3">Login Successful!</h1>
                    <p class="text-muted mb-4">Welcome to Email Summarizer</p>
                    <a href="/dashboard" class="btn btn-success btn-lg">
                        <i class="fas fa-tachometer-alt me-2"></i>Go to Dashboard
                    </a>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''
        else:
            return '''<!DOCTYPE html>
<html>
<head>
    <title>Login Failed - Email Summarizer</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body { background: linear-gradient(135deg, #dc3545 0%, #fd7e14 100%); min-height: 100vh; }
        .error-card { background: rgba(255,255,255,0.95); backdrop-filter: blur(10px); border-radius: 15px; box-shadow: 0 15px 35px rgba(0,0,0,0.1); }
        .btn-danger { background: linear-gradient(45deg, #dc3545, #fd7e14); border: none; }
        .btn-outline-secondary { border-color: #6c757d; color: #6c757d; }
        .btn-outline-secondary:hover { background-color: #6c757d; border-color: #6c757d; }
        .shake { animation: shake 0.5s ease-in-out; }
        @keyframes shake {
            0%, 100% { transform: translateX(0); }
            25% { transform: translateX(-5px); }
            75% { transform: translateX(5px); }
        }
    </style>
</head>
<body>
    <div class="container d-flex justify-content-center align-items-center min-vh-100">
        <div class="col-md-6 col-lg-4">
            <div class="card error-card shake">
                <div class="card-body p-5 text-center">
                    <i class="fas fa-exclamation-triangle fa-4x text-danger mb-4"></i>
                    <h1 class="fw-bold text-danger mb-3">Login Failed</h1>
                    <div class="alert alert-danger" role="alert">
                        <i class="fas fa-times-circle me-2"></i>
                        <strong>Invalid credentials!</strong><br>
                        Please check your email and password.
                    </div>
                    <div class="mb-4">
                        <p class="text-muted mb-3">Possible reasons:</p>
                        <ul class="list-unstyled text-muted small">
                            <li><i class="fas fa-dot-circle me-2 text-warning"></i>Account doesn\'t exist</li>
                            <li><i class="fas fa-dot-circle me-2 text-warning"></i>Wrong password</li>
                            <li><i class="fas fa-dot-circle me-2 text-warning"></i>Typo in email address</li>
                        </ul>
                    </div>
                    <div class="d-grid gap-2">
                        <a href="/login" class="btn btn-danger btn-lg">
                            <i class="fas fa-redo me-2"></i>Try Again
                        </a>
                        <a href="/signup" class="btn btn-outline-secondary">
                            <i class="fas fa-user-plus me-2"></i>Create New Account
                        </a>
                        <a href="/" class="btn btn-outline-secondary">
                            <i class="fas fa-home me-2"></i>Back to Home
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''
    
    return '''<!DOCTYPE html>
<html>
<head>
    <title>Login - Email Summarizer</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }
        .login-card { background: rgba(255,255,255,0.95); backdrop-filter: blur(10px); border-radius: 15px; box-shadow: 0 15px 35px rgba(0,0,0,0.1); }
        .btn-primary { background: linear-gradient(45deg, #667eea, #764ba2); border: none; }
        .form-control:focus { border-color: #667eea; box-shadow: 0 0 0 0.2rem rgba(102, 126, 234, 0.25); }
    </style>
</head>
<body>
    <div class="container d-flex justify-content-center align-items-center min-vh-100">
        <div class="col-md-6 col-lg-4">
            <div class="card login-card">
                <div class="card-body p-5">
                    <div class="text-center mb-4">
                        <i class="fas fa-envelope-open-text fa-3x text-primary mb-3"></i>
                        <h2 class="fw-bold">Email Summarizer</h2>
                        <p class="text-muted">Sign in to your account</p>
                    </div>
                    <form method="POST">
                        <div class="mb-3">
                            <label class="form-label"><i class="fas fa-envelope me-2"></i>Email</label>
                            <input type="email" class="form-control form-control-lg" name="email" required>
                        </div>
                        <div class="mb-4">
                            <label class="form-label"><i class="fas fa-lock me-2"></i>Password</label>
                            <input type="password" class="form-control form-control-lg" name="password" required>
                        </div>
                        <button type="submit" class="btn btn-primary btn-lg w-100 mb-3">
                            <i class="fas fa-sign-in-alt me-2"></i>Sign In
                        </button>
                    </form>
                    <div class="text-center">
                        <p class="mb-0">Don\'t have an account? <a href="/signup" class="text-primary fw-bold">Sign up here</a></p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        app_password = request.form['app_password']
        
        if db.create_user(name, email, password, app_password):
            return '''<!DOCTYPE html>
<html>
<head>
    <title>Account Created</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body { background: linear-gradient(135deg, #28a745 0%, #20c997 100%); min-height: 100vh; }
        .success-card { background: rgba(255,255,255,0.95); backdrop-filter: blur(10px); border-radius: 15px; box-shadow: 0 15px 35px rgba(0,0,0,0.1); }
    </style>
</head>
<body>
    <div class="container d-flex justify-content-center align-items-center min-vh-100">
        <div class="col-md-6">
            <div class="card success-card">
                <div class="card-body p-5 text-center">
                    <i class="fas fa-user-check fa-5x text-success mb-4"></i>
                    <h1 class="fw-bold text-success mb-3">Account Created!</h1>
                    <p class="text-muted mb-4">Your account has been successfully created</p>
                    <a href="/login" class="btn btn-success btn-lg">
                        <i class="fas fa-sign-in-alt me-2"></i>Login Now
                    </a>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''
        else:
            return '''<!DOCTYPE html>
<html>
<head>
    <title>Signup Error - Email Summarizer</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body { background: linear-gradient(135deg, #ffc107 0%, #fd7e14 100%); min-height: 100vh; }
        .error-card { background: rgba(255,255,255,0.95); backdrop-filter: blur(10px); border-radius: 15px; box-shadow: 0 15px 35px rgba(0,0,0,0.1); }
        .btn-warning { background: linear-gradient(45deg, #ffc107, #fd7e14); border: none; color: white; }
        .btn-outline-secondary { border-color: #6c757d; color: #6c757d; }
        .btn-outline-secondary:hover { background-color: #6c757d; border-color: #6c757d; }
        .bounce { animation: bounce 0.6s ease-in-out; }
        @keyframes bounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }
    </style>
</head>
<body>
    <div class="container d-flex justify-content-center align-items-center min-vh-100">
        <div class="col-md-6 col-lg-4">
            <div class="card error-card bounce">
                <div class="card-body p-5 text-center">
                    <i class="fas fa-user-times fa-4x text-warning mb-4"></i>
                    <h1 class="fw-bold text-warning mb-3">Account Exists</h1>
                    <div class="alert alert-warning" role="alert">
                        <i class="fas fa-info-circle me-2"></i>
                        <strong>Email already registered!</strong><br>
                        This email address is already in use.
                    </div>
                    <div class="mb-4">
                        <p class="text-muted mb-3">What you can do:</p>
                        <ul class="list-unstyled text-muted small">
                            <li><i class="fas fa-dot-circle me-2 text-info"></i>Login with existing account</li>
                            <li><i class="fas fa-dot-circle me-2 text-info"></i>Use different email address</li>
                            <li><i class="fas fa-dot-circle me-2 text-info"></i>Contact support if needed</li>
                        </ul>
                    </div>
                    <div class="d-grid gap-2">
                        <a href="/login" class="btn btn-warning btn-lg">
                            <i class="fas fa-sign-in-alt me-2"></i>Login Instead
                        </a>
                        <a href="/signup" class="btn btn-outline-secondary">
                            <i class="fas fa-redo me-2"></i>Try Different Email
                        </a>
                        <a href="/" class="btn btn-outline-secondary">
                            <i class="fas fa-home me-2"></i>Back to Home
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''
    
    return '''<!DOCTYPE html>
<html>
<head>
    <title>Sign Up - Email Summarizer</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }
        .signup-card { background: rgba(255,255,255,0.95); backdrop-filter: blur(10px); border-radius: 15px; box-shadow: 0 15px 35px rgba(0,0,0,0.1); }
        .btn-success { background: linear-gradient(45deg, #28a745, #20c997); border: none; }
        .form-control:focus { border-color: #28a745; box-shadow: 0 0 0 0.2rem rgba(40, 167, 69, 0.25); }
        .alert-info { background: linear-gradient(45deg, #17a2b8, #6f42c1); color: white; border: none; }
    </style>
</head>
<body>
    <div class="container d-flex justify-content-center align-items-center min-vh-100 py-4">
        <div class="col-md-8 col-lg-6">
            <div class="card signup-card">
                <div class="card-body p-5">
                    <div class="text-center mb-4">
                        <i class="fas fa-user-plus fa-3x text-success mb-3"></i>
                        <h2 class="fw-bold">Create Account</h2>
                        <p class="text-muted">Join Email Summarizer today</p>
                    </div>
                    
                    <div class="alert alert-info mb-4">
                        <h6><i class="fas fa-info-circle me-2"></i>Gmail App Password Setup:</h6>
                        <small>
                            1. Go to <a href="https://myaccount.google.com/" target="_blank" class="text-white"><u>Google Account</u></a><br>
                            2. Security → 2-Step Verification (enable first)<br>
                            3. App passwords → Mail → Generate<br>
                            4. Copy the 16-character password below
                        </small>
                    </div>
                    
                    <form method="POST">
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label"><i class="fas fa-user me-2"></i>Full Name</label>
                                <input type="text" class="form-control" name="name" required>
                            </div>
                            <div class="col-md-6 mb-3">
                                <label class="form-label"><i class="fas fa-envelope me-2"></i>Gmail Address</label>
                                <input type="email" class="form-control" name="email" required>
                            </div>
                        </div>
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label"><i class="fas fa-lock me-2"></i>Password</label>
                                <input type="password" class="form-control" name="password" required>
                            </div>
                            <div class="col-md-6 mb-4">
                                <label class="form-label"><i class="fas fa-key me-2"></i>Gmail App Password</label>
                                <input type="text" class="form-control" name="app_password" placeholder="16-character password" required>
                            </div>
                        </div>
                        <button type="submit" class="btn btn-success btn-lg w-100 mb-3">
                            <i class="fas fa-user-plus me-2"></i>Create Account
                        </button>
                    </form>
                    <div class="text-center">
                        <p class="mb-0">Already have an account? <a href="/login" class="text-success fw-bold">Login here</a></p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', user=session)

@app.route('/email-summarizer')
def email_summarizer():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('email_summarizer.html', user=session)

@app.route('/history')
def history():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    summaries = db.get_user_summaries(session['user_id'])
    return render_template('history.html', user=session, summaries=summaries)

@app.route('/settings', methods=['GET', 'POST'])
def settings():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        theme = request.form['theme']
        db.update_user_theme(session['user_id'], theme)
        session['theme'] = theme
        return redirect(url_for('settings'))
    
    return render_template('settings.html', user=session)

@app.route('/api/emails')
def get_emails():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    fetcher = EmailFetcher(session['email'], session['app_password'])
    try:
        fetcher.connect()
        emails = fetcher.get_emails(20)
        fetcher.close()
        return jsonify(emails)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/dashboard-stats')
def dashboard_stats():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    # Get user's summary counts
    summaries = db.get_user_summaries(session['user_id'])
    summary_count = len(summaries)
    today_summaries = db.get_today_summaries_count(session['user_id'])
    
    # Try to get email count
    try:
        fetcher = EmailFetcher(session['email'], session['app_password'])
        fetcher.connect()
        
        # Get actual total email count from Gmail
        total_email_count = fetcher.get_total_email_count()
        
        # Also get recent emails for processing
        emails = fetcher.get_emails(20)
        fetcher.close()
        
        email_count = total_email_count  # Use actual Gmail count
        # Correct unread calculation: Total emails - Summarized emails = Unread emails
        unread_count = max(0, email_count - summary_count)
        
        print(f"Gmail total emails: {total_email_count}, Recent emails fetched: {len(emails)}")
        
    except Exception as e:
        print(f"Email fetch error: {e}")
        email_count = 0
        unread_count = 0
    
    return jsonify({
        'total_emails': email_count,
        'total_summaries': summary_count,
        'unread_emails': unread_count,
        'today_activity': today_summaries
    })

@app.route('/api/summarize/<email_id>')
def summarize_email(email_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    import time
    time.sleep(1)  # Add delay to avoid rate limits
    
    fetcher = EmailFetcher(session['email'], session['app_password'])
    ai_summarizer = EmailSummarizer()
    simple_summarizer = SimpleSummarizer()
    
    try:
        fetcher.connect()
        emails = fetcher.get_emails(50)
        email_data = next((e for e in emails if e['id'] == email_id), None)
        fetcher.close()
        
        if not email_data:
            return jsonify({'error': 'Email not found'}), 404
        
        # Try AI first, fallback to simple summarizer
        summary = ai_summarizer.summarize_email(email_data['body'])
        
        # If AI fails, use simple summarizer
        if ('failed' in summary.lower() or 'error' in summary.lower() or 
            len(summary) < 20 or 'requires your attention' in summary.lower()):
            summary = simple_summarizer.summarize_email(email_data['body']) + ' (Local Summary)'
        
        # Save summary to database
        db.save_summary(session['user_id'], email_data['subject'], email_data['sender'], summary)
        
        return jsonify({'summary': summary})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)