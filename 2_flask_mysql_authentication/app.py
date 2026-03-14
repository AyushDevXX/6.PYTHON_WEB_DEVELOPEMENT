from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, ValidationError
from bcrypt import hashpw, gensalt, checkpw
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config['WTF_CSRF_ENABLED'] = False

# MySQL Configuration
app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = "ayush@2002dyn@mite"
app.config["MYSQL_DB"] = "authdatabase"
app.secret_key = "secret_key"

mysql = MySQL(app)

# Register form
class RegisterForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Register")

    def validate_email(self, field):
        cursor = mysql.connection.cursor()
        cursor.execute("SELECT * FROM users WHERE email = %s", (field.data,))
        user = cursor.fetchone()
        cursor.close()
        if user:
            raise ValidationError("Email already exists")

class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Register")

@app.route("/")
def index():
    return render_template("index.html")


# register route
@app.route("/register", methods=["GET", "POST"])
def register():
    print("hello")
    form = RegisterForm()
    if form.validate_on_submit():  # Ensure form is submitted and validated properly
        print("form is valid")
        name = form.name.data
        email = form.email.data
        password = form.password.data

        # Hash the password
        hashed_password = hashpw(password.encode("utf-8"), gensalt())

        # Store data into the database
        cursor = mysql.connection.cursor()
        cursor.execute("INSERT INTO users(name, email, password) VALUES (%s, %s, %s)", (name, email, hashed_password))
        mysql.connection.commit()
        cursor.close()

        return redirect(url_for("login"))
    else:
        print("form is invalid")
        print(form.errors)
    return render_template("register.html", form=form)


# login route
@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data

        cursor = mysql.connection.cursor()
        cursor.execute("select * from users where email = %s", (email,))
        user = cursor.fetchone()
        if user and checkpw(password.encode("utf-8"), user[3].encode("utf-8")):
            session["user_id"] = user[0]
            return redirect(url_for("dashboard"))
        else:
            flash("Login failed, Please check your email and password")
            return redirect(url_for("login"))
    return render_template("login.html", form=form)

# route for showing the dashboard to the logged in user
@app.route("/dashboard")
def dashboard():
    if "user_id" in session:
        user_id = session["user_id"]

        cursor = mysql.connection.cursor()
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        cursor.close()

        if user:
            return render_template("dashboard.html", user=user)
        
    return redirect(url_for("login"))

# route for logout
@app.route("/logout", methods=["GET"])
def logout():
    session.pop("user_id", None)
    flash("you have been logged out successfully")
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
