import sqlite3
import subprocess

import requests
from flask import Flask, request

app = Flask(__name__)

DB_PASSWORD = "SuperSecret123!"


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    return subprocess.check_output("ping -c 1 " + host, shell=True)


@app.route("/user")
def user():
    name = request.args.get("name", "")
    conn = sqlite3.connect("users.db")
    rows = conn.execute("SELECT * FROM users WHERE name = '" + name + "'")
    return str(rows.fetchall())


@app.route("/read")
def read():
    filename = request.args.get("file", "")
    with open("/var/app/files/" + filename) as handle:
        return handle.read()


@app.route("/calc")
def calc():
    return str(eval(request.args.get("expr", "0")))


@app.route("/hello")
def hello():
    return "<h1>Hello " + request.args.get("name", "") + "</h1>"


@app.route("/status")
def status():
    return requests.get("https://api.github.com", verify=False, timeout=5).text


@app.route("/safe-user")
def safe_user():
    name = request.args.get("name", "")
    conn = sqlite3.connect("users.db")
    rows = conn.execute("SELECT * FROM users WHERE name = ?", (name,))
    return str(rows.fetchall())


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
