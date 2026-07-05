from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mchanc@1608",
    database="employees"
)

cursor = db.cursor()
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        location = request.form["location"]
        salary = request.form["salary"]
        job_title = request.form["job_title"]

        if len(name) > 100:
            return "Name is too long."

        if len(location) > 100:
            return "Location is too long."

        if len(job_title) > 100:
            return "Job title is too long."

        try:
            salary = float(salary)
        except ValueError:
            return "Salary must be a number."

        if salary < 0:
            return "Salary cannot be negative."

        try:
            cursor.execute(
                """
                INSERT INTO employee(name, location, salary, job_title)
                VALUES (%s, %s, %s, %s)
                """,
                (name, location, salary, job_title)
            )

            db.commit()

        except mysql.connector.Error:
            return "Error: Invalid data. Please check your input."

    cursor.execute("SELECT * FROM employee")
    employees = cursor.fetchall()

    return render_template("index.html", employees=employees)

app.run(debug=True)