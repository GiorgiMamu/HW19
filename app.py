from flask import Flask, render_template, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from forms import StudentForm

app = Flask(__name__)
app.config['SECRET_KEY'] = '3000d4116f5b95307c44a2ab577ed60a'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(60), nullable=False, unique=True)
    course = db.Column(db.String(50), nullable=False)
    grade = db.Column(db.Float, nullable=False)
    date = db.Column(db.Date, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f'<Student {self.name} - {self.course}>'

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    students = Student.query.all()
    return render_template('index.html', students=students)

@app.route('/add', methods=['GET', 'POST'])
def add():
    form = StudentForm()
    if form.validate_on_submit():
        student = Student(
            name=form.name.data,
            email=form.email.data,
            course=form.course.data,
            grade=form.grade.data,
            date=form.date.data
        )
        db.session.add(student)
        db.session.commit()
        flash('student added successfully', 'success')
        return redirect(url_for('index'))
    return render_template('add.html', form=form)

if __name__ == '__main__':
    app.run(debug=True)