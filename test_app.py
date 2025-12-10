from flask import Flask

app = Flask(__name__)

@app.route('/')
def test():
    return "Test - This should show the login page instead!"

if __name__ == '__main__':
    print("Starting test app...")
    app.run(debug=True, port=5001)