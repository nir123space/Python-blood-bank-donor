from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="P@$$w0rd",   # Put your MySQL password here
    database="blood_donor_db"
)

@app.route('/')
def index():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM donors")
    donors = cursor.fetchall()
    return render_template("index.html", donors=donors)

@app.route('/add', methods=['POST'])
def add_donor():
    name = request.form['name']
    age = request.form['age']
    gender = request.form['gender']
    blood_group = request.form['blood_group']
    phone = request.form['phone']

    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO donors (name, age, gender, blood_group, phone)
        VALUES (%s, %s, %s, %s, %s)
    """, (name, age, gender, blood_group, phone))
    db.commit()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete_donor(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM donors WHERE id=%s", (id,))
    db.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)