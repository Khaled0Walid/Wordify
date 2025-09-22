from flask import Flask, render_template, request, redirect, url_for

from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)


# Database configuration (SQLite file inside project)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///school.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)     # Required
    email = db.Column(db.String(120), unique=True, nullable=False)  # Required + unique
    password = db.Column(db.String(200), nullable=False) # Required
    age = db.Column(db.Integer, nullable=True)           # Optional
    level = db.Column(db.String(50), nullable=True)      # e.g., Beginner, Intermediate

    def __repr__(self):
        return f"<Student {self.name}>"





class Teacher(db.Model):
    __tablename__ = "teachers" 

    id = db.Column(db.Integer , primary_key=True )
    name = db.Column(db.String(100), nullable=False)         # Required
    email = db.Column(db.String(120), unique=True, nullable=False)  # Required + unique
    password = db.Column(db.String(200), nullable=False)     # Required

    specialization = db.Column(db.String(100), nullable=False)  # e.g., English, French
    experience = db.Column(db.Integer, nullable=True)        # Years of teaching
    bio = db.Column(db.Text, nullable=True)                  # Optional long description
    hourly_rate = db.Column(db.Float, nullable=True)         # Teacher's rate ($/hour)
    available = db.Column(db.Boolean, default=True)          # Is teacher available for lessons?


    def __repr__(self):
        return f"<Teacher {self.name}>"
    
@app.route("/signup-teacher", methods=["GET", "POST"])


def signup_teacher():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        specialization = request.form["specialization"]
        experience = request.form["experience"]
        bio = request.form["bio"]
        hourly_rate = request.form["hourly_rate"]
        available = request.form.get("available")  # checkbox returns "on" if checked

        # Create new teacher object
        new_teacher = Teacher(
            name=name,
            email=email,
            password=password,  # later we’ll hash this
            specialization=specialization,
            experience=int(experience) if experience else None,
            bio=bio if bio else None,
            hourly_rate=float(hourly_rate) if hourly_rate else None,
            available=True if available else False
        )

        # Save to database
        db.session.add(new_teacher)
        db.session.commit()

        return redirect(url_for("home"))  # go back home after signup
    

    return render_template("signup_teacher.html")
    
        
################################################################################

@app.route("/signup-student", methods=["GET", "POST"])
def signup_student():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        age = request.form["age"]
        level = request.form["level"]

        # Create new student object
        new_student = Student(
            name=name,
            email=email,
            password=password,  # later hash this
            age=int(age) if age else None,
            level=level if level else None
        )

        db.session.add(new_student)
        db.session.commit()

        return redirect(url_for("home"))

    return render_template("signup_student.html")


####################################################################################
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/choose-role")
def choose_role():
    return render_template("choose_role.html")




from app import db, app

with app.app_context():
    db.create_all()


if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # create database tables
    app.run(debug=True)
