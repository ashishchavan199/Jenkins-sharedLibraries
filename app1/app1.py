#app1.py
from flask import Flask, jsonify
app = Flask(__name__)

@app.get('/')
def hello():
    return jsonify(
        app = "app1",
        message = "Welcome to - app1!",
        sub_title = "Friendly greetings from app1",
        tips = "Build with Flask | shipped by Jenkins | running in Docker"
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)