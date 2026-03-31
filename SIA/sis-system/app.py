from flask import Flask, request, jsonify, render_template, redirect, session
import sqlite3
from flask_cors import CORS

app = Flask(__name__)
app.secret_key = "secret123"
CORS(app)

def get_db():
    return sqlite3.connect("database.db")


conn = get_db()
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password TEXT
)
""")
cursor.execute("INSERT OR IGNORE INTO users VALUES ('admin','1234')")


cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id TEXT PRIMARY KEY,
    name TEXT,
    course TEXT,
    status TEXT
)
""")

conn.commit()
conn.close()


@app.route('/')
def login_page():
    return render_template("login.html")

@app.route('/login', methods=['POST'])
def login():
    data = request.form
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?",
                   (data['username'], data['password']))
    user = cursor.fetchone()
    conn.close()

    if user:
        session['user'] = user[0]
        return redirect('/dashboard')
    return "Invalid login"

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')
    return render_template("dashboard.html")

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


@app.route('/api/students', methods=['GET'])
def get_students():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()

    return jsonify([{
        "student_id": r[0],
        "name": r[1],
        "course": r[2],
        "status": r[3]
    } for r in rows])


@app.route('/api/students/<student_id>', methods=['GET'])
def get_student(student_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
    s = cursor.fetchone()
    conn.close()

    if not s:
        return jsonify({"message": "Not found"}), 404

    return jsonify({
        "student_id": s[0],
        "name": s[1],
        "course": s[2],
        "status": s[3]
    })


@app.route('/api/students', methods=['POST'])
def add_student():
    data = request.json
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO students VALUES (?, ?, ?, ?)",
                   (data['student_id'], data['name'], data['course'], data['status']))

    conn.commit()
    conn.close()

    return jsonify({"message": "Student added"})

@app.route('/api/students/<student_id>', methods=['PUT'])
def update_student(student_id):
    data = request.json
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE students SET name=?, course=?, status=? WHERE id=?
    """, (data['name'], data['course'], data['status'], student_id))

    conn.commit()
    conn.close()

    return jsonify({"message": "Updated"})

@app.route('/api/students/<student_id>', methods=['PATCH'])
def patch_student(student_id):
    data = request.json
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("UPDATE students SET status=? WHERE id=?",
                   (data['status'], student_id))

    conn.commit()
    conn.close()

    return jsonify({"message": "Status updated"})


@app.route('/api/students/<student_id>', methods=['DELETE'])
def delete_student(student_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Deleted"})


if __name__ == '__main__':
    app.run(port=4000, debug=True)