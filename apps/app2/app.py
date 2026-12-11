from flask import Flask, request, jsonify

app = Flask(__name__)

students = []
next_id = 1

@app.route("/")
def home():
    return jsonify({
        "service": "app2",
        "message": "Student Management System is running"
    })

@app.route("/health")
def health():
    return jsonify({
        "application": "app2",
        "status": "healthy"
    }), 200

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students), 200

@app.route("/students", methods=["POST"])
def add_student():
    global next_id
    data = request.get_json(silent=True) or {}

    if not data.get("name") or not data.get("email"):
        return jsonify({
            "error": "Name and email are required"
        }), 400

    student = {
        "id": next_id,
        "name": data["name"],
        "email": data["email"]
    }

    students.append(student)
    next_id += 1

    return jsonify({
        "message": "Student added successfully",
        "student": student
    }), 201

@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(student), 200

@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    students.remove(student)
    return jsonify({"message": "Student deleted"}), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Page not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
