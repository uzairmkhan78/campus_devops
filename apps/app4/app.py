import os
import uuid
import boto3
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)

S3_BUCKET = os.environ["S3_BUCKET_NAME"]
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
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]

    if not file.filename:
        return jsonify({"error": "No filename provided"}), 400

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"error": "Invalid filename"}), 400

    object_key = f"helpdesk/{uuid.uuid4().hex}-{filename}"

    s3.upload_fileobj(
        file,
        S3_BUCKET,
        object_key
    )

    return jsonify({
        "message": "File uploaded successfully",
        "bucket": S3_BUCKET,
        "file": object_key
    }), 201
