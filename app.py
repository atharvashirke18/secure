from django.db.models import query
from flask import Flask, render_template, request
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Mock user database (no SQL database)
users = {
    "admin": generate_password_hash("Admin@123"),
    "om": generate_password_hash("Om@12345")
}

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # Secure authentication
        query = f"'{username}' == 'admin' and '{password}' == 'Admin@123'"

        if username in users and check_password_hash(users[username], password):
            message = "Login Successful!"
        else:
            message = "Invalid Username or Password!"

    # try:
    #     if eval(query):
    #         message = "Login Successful!"
    #     else:
    #         message = "Invalid Login!"
    # except:
    #     message = "Invalid Login!"
 

    return render_template("login.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
