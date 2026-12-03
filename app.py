
from flask import Flask, render_template, request
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Mock SQL database (temporary)
db = sqlite3.connect(":memory:", check_same_thread=False)
db.execute("CREATE TABLE users (username TEXT, password TEXT)")
db.execute("INSERT INTO users VALUES ('admin', 'Admin@123')")
db.execute("INSERT INTO users VALUES ('om', 'Om@12345')")

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # VULNERABLE CODE: SQL INJECTION
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        result = db.execute(query).fetchone()

        # SECURE CODING: Uncomment this and comment vulnerable query above
        # query = "SELECT * FROM users WHERE username=? AND password=?"
        # result = db.execute(query, (username, password)).fetchone()

        if result:
            message = "Login Successful!"
        else:
            message = "Invalid Login!"

        

        # SECURE PASSWORD HASHING (production-style improvement):
        # Store password hashes and verify using check_password_hash()
        # Never store plaintext passwords in a real application.

    return render_template("login.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
