import os
import uuid
import boto3

from botocore.exceptions import ClientError, BotoCoreError
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

s3 = boto3.client("s3", region_name=AWS_REGION)

@app.route("/")
def home():
    return jsonify({
        "service": "app4",
        "message": "IT Helpdesk is running"
    })

@app.route("/health")
def health():
    return jsonify({
        "application": "app4",
        "status": "healthy"
    }), 200

@app.route("/upload", methods=["POST"])
def upload_file():
    bucket = os.getenv("S3_BUCKET_NAME")

    if not bucket:
        return jsonify({
            "error": "File storage is not configured"
        }), 503

    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]

    if not file.filename:
        return jsonify({"error": "No filename provided"}), 400

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"error": "Invalid filename"}), 400

    object_key = f"helpdesk/{uuid.uuid4().hex}-{filename}"

    try:
        s3.upload_fileobj(file, bucket, object_key)

        return jsonify({
            "message": "File uploaded successfully",
            "bucket": bucket,
            "file": object_key
        }), 201

    except (ClientError, BotoCoreError):
        app.logger.exception("S3 upload failed")
        return jsonify({
            "error": "File storage is currently unavailable"
        }), 503

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Page not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
