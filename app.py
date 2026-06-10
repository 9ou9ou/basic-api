import os

from flask import Flask, jsonify

app = Flask(__name__)
app_message = os.getenv("APP_MESSAGE", "Hello from Docker!")


@app.get("/")
def index():
    return jsonify(message=app_message)


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000)
