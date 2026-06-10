from flask import Flask, request
import bcrypt
import json
import os

app = Flask(__name__)

FILE = "users.json"

if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        json.dump({}, f)

def load_users():
    with open(FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(FILE, "w") as f:
        json.dump(users, f)

@app.route("/")
def home():
    return """
    <h2>Secure Login System</h2>
    <a href='/register'>Register</a><br><br>
    <a href='/login'>Login</a>
    """

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        users = load_users()

        hashed = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        ).decode()

        users[username] = hashed
        save_users(users)

        return "Registration Successful!"

    return '''
    <form method="post">
    Username:<br>
    <input name="username"><br>
    Password:<br>
    <input type="password" name="password"><br><br>
    <button type="submit">Register</button>
    </form>
    '''

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        users = load_users()

        if username in users:

            if bcrypt.checkpw(
                password.encode(),
                users[username].encode()
            ):
                return "Login Successful!"

        return "Invalid Credentials!"

    return '''
    <form method="post">
    Username:<br>
    <input name="username"><br>
    Password:<br>
    <input type="password" name="password"><br><br>
    <button type="submit">Login</button>
    </form>
    '''

if __name__ == "__main__":
    app.run(debug=True)