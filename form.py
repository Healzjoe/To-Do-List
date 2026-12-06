from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length


class TaskForm(FlaskForm):
    name = StringField("Task", validators=[DataRequired(), Length(max=80)])
    submit = SubmitField("Add Task")