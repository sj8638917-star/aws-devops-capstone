from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Enterprise E-Commerce Platform",
        "status": "Success",
        "project": "AWS DevOps Capstone"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "Healthy",
        "service": "Flask Backend"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)