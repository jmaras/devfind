import os
import re
from skills import SKILL_CATEGORIES
from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or os.urandom(24)
app.config["TEMPLATES_AUTO_RELOAD"] = True
db = SQL("sqlite:///devfind.db")

@app.after_request
def after_request(response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

@app.route("/")
def index():
    # Home page
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    # User login
    # AI usage disclaimer: ChatGPT outlined session-based login flow
    session.clear()
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if not username or not password:
            flash("Must provide username and password.")
            return render_template("login.html")
        rows = db.execute("SELECT * FROM users WHERE username = ?", username)
        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], password):
            flash("Invalid username and/or password.")
            return render_template("login.html")
        session["user_id"] = rows[0]["id"]
        return redirect("/")
    return render_template("login.html")

@app.route("/logout")
def logout():
    # Log user out
    session.clear()
    return redirect("/")

@app.route("/profile", methods=["GET", "POST"])
def profile():
    # Display and update own profile
    # AI usage disclaimer: ChatGPT sketched the GET/POST split for profile updates
    if "user_id" not in session:
        return redirect("/login")
    user_id = session["user_id"]

    if request.method == "POST":
        name         = request.form.get("name", "").strip()
        about        = request.form.get("about", "").strip()
        availability = request.form.get("availability", "").strip()
        phone        = request.form.get("phone", "").strip()
        email        = request.form.get("email", "").strip()
        github_url   = request.form.get("github_url", "").strip()

        db.execute("""
            UPDATE users
               SET name         = ?,
                   about        = ?,
                   availability = ?,
                   phone        = ?,
                   email        = ?,
                   github_url   = ?
             WHERE id = ?
        """, name or None, about, availability, phone, email, github_url, user_id)

        selected = request.form.getlist("skills")
        db.execute("DELETE FROM skills WHERE user_id = ?", user_id)
        for skill in selected:
            db.execute("INSERT INTO skills (user_id, skill) VALUES (?, ?)", user_id, skill)

        flash("Profile updated.")
        return redirect("/profile")

    user = db.execute("""
        SELECT username, name, about, availability, phone, email, github_url
          FROM users WHERE id = ?
    """, user_id)[0]
    skills = [r["skill"] for r in db.execute("SELECT skill FROM skills WHERE user_id = ?", user_id)]

    return render_template("profile.html",
                           username     = user["username"],
                           name         = user["name"],
                           about        = user["about"],
                           availability = user["availability"],
                           phone        = user["phone"],
                           email        = user["email"],
                           github_url   = user["github_url"],
                           skills       = skills,
                           categories   = SKILL_CATEGORIES)


@app.route("/register", methods=["GET", "POST"])
def register():
    # User registration
    # AI usage disclaimer: ChatGPT offered structure for form validation
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")
        if not username or not password or not confirmation:
            flash("Username and password are required.")
            return render_template("register.html")
        if password != confirmation:
            flash("Passwords do not match.")
            return render_template("register.html")
        if len(password) < 7 or not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            flash("Password must be at least 7 characters long and include at least one special character.")
            return render_template("register.html")
        rows = db.execute("SELECT id FROM users WHERE username = ?", username)
        if len(rows) > 0:
            flash("Username already taken.")
            return render_template("register.html")
        hash_pw = generate_password_hash(password)
        user_id = db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", username, hash_pw)
        session.clear()
        session["user_id"] = user_id
        return redirect("/")
    return render_template("register.html")

@app.route("/search", methods=["GET", "POST"])
def search():
    # Search developers by skills
    # AI usage disclaimer: ChatGPT suggested the basic join/query for skill search
    if "user_id" not in session:
        flash("Please log in to use the search.")
        return redirect("/login")

    if request.method == "POST":
        selected = request.form.getlist("skills")
        if not selected:
            flash("Please select at least one skill.")
            return render_template("search.html", categories=SKILL_CATEGORIES)

        placeholders = ",".join("?" for _ in selected)
        query = f"""
            SELECT DISTINCT u.id, u.username
              FROM users u
              JOIN skills s ON u.id = s.user_id
             WHERE s.skill IN ({placeholders})
        """
        results = db.execute(query, *selected)

        return render_template("search_results.html",
                               results=results,
                               categories=SKILL_CATEGORIES)
    else:
        return render_template("search.html", categories=SKILL_CATEGORIES)

@app.route("/user/<int:user_id>")
def user_profile(user_id):
     # Display another dev's profile
    user = db.execute("""
        SELECT username, name, about, availability, phone, email, github_url
          FROM users WHERE id = ?
    """, user_id)
    if not user:
        abort(404)
    user = user[0]
    skills = [r["skill"] for r in db.execute("SELECT skill FROM skills WHERE user_id = ?", user_id)]
    display_name = user["name"] or user["username"]
    back_url = request.referrer or url_for('search')
    return render_template("user_profile.html",
                           username     = user["username"],
                           name         = user["name"],
                           about        = user["about"],
                           availability = user["availability"],
                           phone        = user["phone"],
                           email        = user["email"],
                           github_url   = user["github_url"],
                           skills       = skills,
                           back_url     = back_url)

if __name__ == "__main__":
    app.run()
