from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Hello from Jenkins CI/CD Pipeline!",
        "image_tag": os.environ.get("IMAGE_TAG", "unknown")
    })

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
