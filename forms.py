from flask_wtf import FlaskForm
from wtforms.fields import (StringField, PasswordField,
                            SubmitField)
from wtforms.validators import DataRequired, equal_to, length

class RegisterForm(FlaskForm):
    username = StringField("Enter Username", validators=[
        DataRequired()
    ])
    password = PasswordField("Enter Password", validators=[
        DataRequired(),
        length(min=6, max=24),
    ])
    confirm_password = PasswordField("Confirm Password", validators=[
        DataRequired(),
        equal_to("password")
    ])

    register = SubmitField("Register")

class LoginForm(FlaskForm):
    username = StringField()
    password = PasswordField()

    login = SubmitField("Log In")