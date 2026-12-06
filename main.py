from flask import Flask, render_template, redirect, url_for
from flask_bootstrap import Bootstrap5
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, EmailField
from wtforms.validators import DataRequired, EqualTo, Length, Email
import os
from dotenv import load_dotenv
load_dotenv()


app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('WTF_FORMS_KEY')
Bootstrap5(app)

class SignUpForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(message="Name is Required")])
    email = EmailField("Email", validators=[DataRequired(message="Email is Required"), Email(message="Please enter a valid domain")])
    password = PasswordField("Password",validators=[DataRequired("Password is Required"), Length(min=8,max=30,message="Must be between 8 and 20 characters"), EqualTo("confirm_password",message="Passwords must match")])
    confirm_password= PasswordField("Confirm Password", validators=[Length(min=8,max=30)])
    button = SubmitField("Create your account")
class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(message="Email is Required"), Email(message="Please enter a valid domain")])
    password = PasswordField("Password",validators=[DataRequired("Password is Required"), Length(min=8,max=30,message="Must be between 8 and 20 characters")])
    button = SubmitField("Login")

@app.route("/", methods=["GET","POST"])
def home():
    form = SignUpForm()
    if form.validate_on_submit():
        # fname = form.username.data.split(" ")[0]
        # print(fname)
        return redirect('/home')
    return render_template("home.html", form=form)

@app.route("/login", methods=["GET","POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
       return redirect('/home')
    return render_template("login.html",form=form)

@app.route("/home")
def dashboard():
    return render_template("dashboard.html")

@app.route('/add_product')
def add_product():
    return render_template("add_product.html")
    
if __name__ == "__main__":
    app.run(debug=True)