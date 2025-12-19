#app2.py
from flask import Flask, jsonify
app = Flask(__name__)

@app.get('/')
def hello():
    return jsonify(
        app = "app2",
        message = "Welcome to - app2!",
        sub_title = "Friendly greetings from app2",
        tips = "Build with Flask | shipped by Jenkins | running in Docker"
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)