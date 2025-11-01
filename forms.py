from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, FloatField, DateField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

class StudentForm(FlaskForm):
    name = StringField('name', validators=[DataRequired()])
    email = EmailField('email', validators=[DataRequired(), Email()])
    course = StringField('course', validators=[DataRequired()])
    grade = FloatField('grade', validators=[DataRequired(), NumberRange(min=0, max=100)])
    date = DateField('date', validators=[DataRequired()])
    submit = SubmitField('add')