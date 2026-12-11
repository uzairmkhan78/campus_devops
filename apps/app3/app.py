import os
import pymysql
from flask import Flask, request, jsonify

app = Flask(__name__)

def get_db_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ.get("DB_PORT", 3306)),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=5
    )

@app.route("/")
def home():
    return jsonify({
        "message": "App3 Notes Service is running"
    })

@app.route("/health")
def health():
    return jsonify({
        "application": "app3",
        "status": "healthy"
    }), 200

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}

    if not data.get("title") or not data.get("content"):
        return jsonify({
            "error": "Title and content are required"
        }), 400

    connection = None

    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO notes (title, content) VALUES (%s, %s)",
                (data["title"], data["content"])
            )
            note_id = cursor.lastrowid

        connection.commit()

        return jsonify({
            "message": "Note saved successfully",
            "id": note_id
        }), 201

    except (pymysql.MySQLError, KeyError, ValueError):
        app.logger.exception("Database operation failed")
        return jsonify({
            "error": "Database is currently unavailable. Please try again later."
        }), 503

    finally:
        if connection:
            connection.close()

@app.route("/notes", methods=["GET"])
def get_notes():
    connection = None

    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM notes ORDER BY id DESC")
            notes = cursor.fetchall()

        return jsonify(notes), 200

    except (pymysql.MySQLError, KeyError, ValueError):
        app.logger.exception("Database operation failed")
        return jsonify({
            "error": "Database is currently unavailable. Please try again later."
        }), 503

    finally:
        if connection:
            connection.close()

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Page not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
