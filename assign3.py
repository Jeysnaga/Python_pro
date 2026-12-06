
# ============================================================
# Data Structures, File I/O & Modules
# Due: 2026-12-03
# Name: Jeyalakshmi Nagarajan
# ============================================================


# ============================================================
# Problem 1: Hello Flask — Basic Routes & Responses
# Create a Flask application with multiple routes that
# return different types of responses.
# ============================================================


# Requirement 1:
# Create a Flask app in a file called app.py

from flask import Flask, jsonify, request

app = Flask(__name__)


# 2:Implement the following routes:


# 2.1 GET /
# Returns a JSON welcome message:
# {"message": "Welcome to the Flask API!", "version": "1.0"}

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the Flask API!",
        "version": "1.0"
    }), 200


# 2.2 GET /about
# Returns JSON with your name and the course name:
# {"developer": "Your Name", "course": "Python Fundamentals"}

@app.route("/about", methods=["GET"])
def about():
    return jsonify({
        "developer": "Jeya",
        "course": "Python Fundamentals"
    }), 200


# 2.3 GET /greet/<name>
# Returns a personalized greeting:
# {"greeting": "Hello, <name>! Welcome to our API."}

@app.route("/greet/<name>", methods=["GET"])
def greet(name):
    return jsonify({
        "greeting": f"Hello, {name}! Welcome to our API."
    }), 200


# 2.4 GET /square/<int:number>
# Returns the square of the number:
# {"number": 5, "square": 25}

@app.route("/square/<int:number>", methods=["GET"])
def square(number):
    return jsonify({
        "number": number,
        "square": number ** 2
    }), 200


# 2.5 GET /status
# Returns the API status with a request count.
# Use a global variable that increments on every request
# to this endpoint.
# {"status": "running", "request_count": 1}

request_count = 0

@app.route("/status", methods=["GET"])
def status():
    global request_count
    request_count += 1

    return jsonify({
        "status": "running",
        "request_count": request_count
    }), 200


# 3:Use jsonify() for all JSON responses.
# Answer: jsonify() is used in all the routes above.


# 4:Set appropriate HTTP status codes (200 for success).
# Answer: All successful GET routes return status code 200.


# 5:Add a route GET /health that returns status code 200
# with {"healthy": true}

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "healthy": True
    }), 200


# ============================================================
# Problem 2: Student Directory API — Full CRUD
# Build a REST API to manage a student directory using
# an in-memory list. No database required.
# Store all data in a Python list of dictionaries.
# ============================================================


# Setup — Start with the following data:

students = [
    {"id": 1, "name": "Aarav", "grade": "A", "email": "aarav@school.com"},
    {"id": 2, "name": "Priya", "grade": "B", "email": "priya@school.com"},
    {"id": 3, "name": "Rohan", "grade": "A", "email": "rohan@school.com"}
]

next_id = 4  # Auto-increment ID counter


# Requirement 1: (8 marks)
# GET /students
# Return all students as a JSON list.

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students), 200


# Requirement 2: (8 marks)
# GET /students/<id>
# Return a single student by ID, or 404 with
# {"error": "Student not found"}

@app.route("/students/<int:id>", methods=["GET"])
def get_student(id):

    for student in students:
        if student["id"] == id:
            return jsonify(student), 200

    return jsonify({
        "error": "Student not found"
    }), 404


# 3: POST /students
# Create a new student from JSON body.
# name, grade and email are required.
# Return the created student with 201 status.
# If any field is missing, return 400 with
# {"error": "Missing required field: <field>"}

@app.route("/students", methods=["POST"])
def create_student():
    global next_id

    data = request.get_json(silent=True)

    # Check whether the JSON body is valid
    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON body"
        }), 400

    # Check required fields
    required_fields = ["name", "grade", "email"]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"Missing required field: {field}"
            }), 400

    # Create a new student
    new_student = {
        "id": next_id,
        "name": data["name"],
        "grade": data["grade"],
        "email": data["email"]
    }

    # Add the student to the list
    students.append(new_student)

    # Increment the ID
    next_id += 1

    return jsonify(new_student), 201


# Requirement 4: (8 marks)
# PUT /students/<id>
# Update an existing student.
# Return the updated student, or 404 if not found.

@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):

    for student in students:
        if student["id"] == id:

            data = request.get_json(silent=True)

            if not isinstance(data, dict):
                return jsonify({
                    "error": "Invalid JSON body"
                }), 400

            # Update the supplied fields.
            # Keep existing values if fields are not supplied.

            student["name"] = data.get("name", student["name"])
            student["grade"] = data.get("grade", student["grade"])
            student["email"] = data.get("email", student["email"])

            return jsonify(student), 200

    return jsonify({
        "error": "Student not found"
    }), 404


# 5# DELETE /students/<id>
# Delete a student.
# Return {"message": "Student deleted"} with 200,
# or 404 if not found.

@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):

    for student in students:
        if student["id"] == id:

            students.remove(student)

            return jsonify({
                "message": "Student deleted"
            }), 200

    return jsonify({
        "error": "Student not found"
    }), 404


# ============================================================
# Run the Flask application
# ============================================================

if __name__ == "__main__":
    app.run(debug=True, port=5000)


