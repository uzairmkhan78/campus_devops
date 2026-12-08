from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Service 1 is running",
        "service": "app1"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "app1"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Page not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500
