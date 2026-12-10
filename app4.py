
import os

import boto3
from dotenv import load_dotenv
from flask import Flask, redirect, render_template_string, request
from werkzeug.utils import secure_filename

load_dotenv()

app = Flask(__name__)

BUCKET = os.getenv("S3_BUCKET")
REGION = os.getenv("AWS_REGION", "ap-south-1")

s3 = boto3.client("s3", region_name=REGION)

HTML = """
<h1>AWS S3 File Upload</h1>

<form method="POST" enctype="multipart/form-data">
    <input type="file" name="file" required>
    <button type="submit">Upload to S3</button>
</form>

<h2>Files in S3</h2>
{% for file in files %}
    <p>{{ file }}</p>
{% endfor %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        uploaded_file = request.files.get("file")

        if uploaded_file and uploaded_file.filename:
            filename = secure_filename(uploaded_file.filename)

            s3.upload_fileobj(
                uploaded_file,
                BUCKET,
                filename
            )

        return redirect("/")

    response = s3.list_objects_v2(Bucket=BUCKET)
    files = [
        obj["Key"] for obj in response.get("Contents", [])
    ]

    return render_template_string(HTML, files=files)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5004, debug=False)

