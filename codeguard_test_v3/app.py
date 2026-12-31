"""Deliberately vulnerable code to test the CodeGuard scanner. Never run or merge."""
import hashlib
import pickle
import sqlite3
import subprocess

import requests
import yaml
from flask import Flask, request

app = Flask(__name__)
DB_PASSWORD = "fake-password-for-scanner-test"


@app.route("/user")
def get_user():
    name = request.args.get("name")
    conn = sqlite3.connect("test.db")
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return str(conn.execute(query).fetchall())


@app.route("/ping")
def ping():
    host = request.args.get("host")
    return subprocess.check_output("ping -c 1 " + host, shell=True)


@app.route("/calc")
def calc():
    return str(eval(request.args.get("expr")))


@app.route("/load", methods=["POST"])
def load():
    return str(pickle.loads(request.data))


@app.route("/config", methods=["POST"])
def config():
    return str(yaml.load(request.data, Loader=yaml.Loader))


@app.route("/file")
def read_file():
    with open("/var/data/" + request.args.get("name")) as handle:
        return handle.read()


@app.route("/fetch")
def fetch():
    return requests.get(request.args.get("url"), verify=False).text


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
