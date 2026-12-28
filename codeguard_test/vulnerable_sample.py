"""Deliberately vulnerable code to test the CodeGuard scanner. Never import, run or merge it."""
import hashlib
import os
import pickle
import sqlite3
import subprocess

import requests
import yaml
from flask import Flask, request

app = Flask(__name__)

# Fake value, not a real credential
DB_PASSWORD = "SuperSecret123-fake"


@app.route("/user")
def get_user():
    # SQL injection
    name = request.args.get("name")
    conn = sqlite3.connect("test.db")
    return str(conn.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall())


@app.route("/ping")
def ping():
    # OS command injection
    host = request.args.get("host")
    return subprocess.check_output("ping -c 1 " + host, shell=True)


@app.route("/calc")
def calc():
    # Code injection
    return str(eval(request.args.get("expr")))


@app.route("/file")
def read_file():
    # Path traversal
    with open(os.path.join("/var/data", request.args.get("path"))) as f:
        return f.read()


@app.route("/load", methods=["POST"])
def load():
    # Unsafe deserialization
    return str(pickle.loads(request.data))


@app.route("/config", methods=["POST"])
def config():
    # Unsafe YAML loading
    return str(yaml.load(request.data, Loader=yaml.Loader))


@app.route("/fetch")
def fetch():
    # SSRF with TLS verification disabled
    return requests.get(request.args.get("url"), verify=False, timeout=5).text


def hash_password(password):
    # Weak password hashing
    return hashlib.md5(password.encode()).hexdigest()
