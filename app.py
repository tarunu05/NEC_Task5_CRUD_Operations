from flask import Flask, render_template, request, redirect, jsonify
import sqlite3
import joblib

app = Flask(__name__)

# Load ML Model
model = joblib.load("model.pkl")


# Database Initialization
def init_db():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL
    )
    """)

    conn.commit()
    conn.close()


init_db()


# HOME PAGE
@app.route('/')
def index():

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")

    students = cur.fetchall()

    conn.close()

    return render_template(
        "index.html",
        students=students
    )


# CREATE
@app.route('/add', methods=['POST'])
def add():

    name = request.form['name']
    age = request.form['age']

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students(name, age) VALUES (?, ?)",
        (name, age)
    )

    conn.commit()
    conn.close()

    return redirect('/')


# UPDATE
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    if request.method == 'POST':

        name = request.form['name']
        age = request.form['age']

        cur.execute(
            "UPDATE students SET name=?, age=? WHERE id=?",
            (name, age, id)
        )

        conn.commit()
        conn.close()

        return redirect('/')

    cur.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    )

    student = cur.fetchone()

    conn.close()

    return render_template(
        "update.html",
        student=student
    )


# DELETE
@app.route('/delete/<int:id>')
def delete(id):

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')


# ML PREDICTION
@app.route('/predict/<int:age>')
def predict(age):

    result = model.predict([[age]])

    return jsonify({
        "Age": age,
        "Category": result[0]
    })


# API
@app.route('/api/students')
def api_students():

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")

    students = cur.fetchall()

    conn.close()

    return jsonify({
        "students": students
    })


if __name__ == '__main__':
    app.run(debug=True)