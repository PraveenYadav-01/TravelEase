from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash

from config import Config
from models.user import db, User

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()


# ================= HOME =================

@app.route("/")
def home():
    return render_template("index.html")


# ================= LOGIN =================

@app.route("/login")
def login():
    return render_template("login.html")


# ================= SIGNUP =================

@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        # Check passwords
        if password != confirm_password:
            flash("Passwords do not match", "danger")
            return redirect(url_for("signup"))

        # Check existing email
        existing_email = User.query.filter_by(email=email).first()

        if existing_email:
            flash("Email already registered", "warning")
            return redirect(url_for("signup"))

        # Check existing phone
        existing_phone = User.query.filter_by(phone=phone).first()

        if existing_phone:
            flash("Phone number already registered", "warning")
            return redirect(url_for("signup"))

        # Encrypt Password
        hashed_password = generate_password_hash(password)

        new_user = User(
            name=name,
            email=email,
            phone=phone,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration Successful. Please Login.", "success")

        return redirect(url_for("login"))

    return render_template("signup.html")


# ================= RUN =================

if __name__ == "__main__":
    app.run(debug=True)