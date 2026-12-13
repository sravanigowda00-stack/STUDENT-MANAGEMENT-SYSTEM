from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = os.path.join(BASE_DIR, "database.db")


# Database connection
def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Create database table
def create_table():
    connection = get_db()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll TEXT NOT NULL,
            department TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            year TEXT
        )
    """)

    connection.commit()
    connection.close()


# Create table when application starts
create_table()


# Home page
@app.route("/")
def home():
    connection = get_db()

    students = connection.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    total = connection.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    departments = connection.execute(
        "SELECT COUNT(DISTINCT department) FROM students"
    ).fetchone()[0]

    connection.close()

    return render_template(
        "index.html",
        students=students,
        total=total,
        departments=departments
    )


# Add student
@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"]
    roll = request.form["roll"]
    department = request.form["department"]
    email = request.form["email"]
    phone = request.form["phone"]
    year = request.form["year"]

    connection = get_db()

    connection.execute("""
        INSERT INTO students
        (name, roll, department, email, phone, year)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, roll, department, email, phone, year))

    connection.commit()
    connection.close()

    return redirect(url_for("home"))


# Edit student
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    connection = get_db()

    if request.method == "POST":
        name = request.form["name"]
        roll = request.form["roll"]
        department = request.form["department"]
        email = request.form["email"]
        phone = request.form["phone"]
        year = request.form["year"]

        connection.execute("""
            UPDATE students
            SET name=?, roll=?, department=?,
                email=?, phone=?, year=?
            WHERE id=?
        """, (name, roll, department, email, phone, year, id))

        connection.commit()
        connection.close()

        return redirect(url_for("home"))

    student = connection.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    ).fetchone()

    connection.close()

    if student is None:
        return "Student not found", 404

    return render_template("edit.html", student=student)


# Delete student
@app.route("/delete/<int:id>")
def delete_student(id):
    connection = get_db()

    connection.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    connection.commit()
    connection.close()

    return redirect(url_for("home"))


# Run application
if __name__ == "__main__":
    app.run()
