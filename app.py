from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

# ---------------- DATABASE SETUP ----------------
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        password TEXT
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        image TEXT
    )''')

    conn.commit()
    conn.close()

init_db()

# ---------------- INSERT PRODUCTS ----------------
def insert_products():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM products")
    count = c.fetchone()[0]

    if count == 0:
        products = [
            ('Teddy Bear', 499, 'teddy.jpg'),
            ('Toy Car', 299, 'car.jpg'),
            ('Doll', 399, 'doll.jpg'),
            ('Remote Car', 999, 'car2.jpg'),
            ('Lego Set', 1499, 'lego.jpg'),
            ('Barbie Doll', 799, 'barbie.jpg'),
            ('Robot Toy', 1299, 'robot.jpg'),
            ('Puzzle Game', 199, 'puzzle.jpg')
        ]

        for p in products:
            c.execute("INSERT INTO products (name, price, image) VALUES (?, ?, ?)", p)

    conn.commit()
    conn.close()

insert_products()

# ---------------- ROUTES ----------------

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/products")
def products():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("SELECT * FROM products")
    items = c.fetchall()

    conn.close()

    return render_template("products.html", products=items)

# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        print("REGISTER:", name, email, password)  # DEBUG

        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                  (name, email, password))
        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        print("FORM SUBMITTED")  # DEBUG

        email = request.form["email"]
        password = request.form["password"]

        print("LOGIN:", email, password)  # DEBUG

        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE email=? AND password=?",
                  (email, password))
        user = c.fetchone()
        conn.close()

        if user:
            session["user"] = user[1]  # name store
            print("LOGIN SUCCESS")  # DEBUG
            return redirect("/")
        else:
            print("LOGIN FAILED")  # DEBUG
            return "Invalid Credentials ❌"

    return render_template("login.html")

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
