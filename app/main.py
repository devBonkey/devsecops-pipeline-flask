"""Mini API volontairement vulnérable - À NE JAMAIS EXPOSER SUR INTERNET.

Sert de cible au pipeline DevSecOps : les scanners doivent trouver
les failles marquées VULN, puis tu les corriges pour faire passer le pipeline au vert.
"""
import sqlite3
import subprocess

from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = "users.db"


def init_db() -> None:
    con = sqlite3.connect(DB_PATH)
    con.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, role TEXT)")
    con.execute("DELETE FROM users")
    con.executemany(
        "INSERT INTO users (name, role) VALUES (?, ?)",
        [("alice", "admin"), ("bob", "user"), ("carol", "user")],
    )
    con.commit()
    con.close()


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/users")
def get_user():
    name = request.args.get("name", "")
    con = sqlite3.connect(DB_PATH)
    # VULN 1 : injection SQL (requête construite par concaténation)
    rows = con.execute(f"SELECT id, name, role FROM users WHERE name = '{name}'").fetchall()
    con.close()
    return jsonify([{"id": r[0], "name": r[1], "role": r[2]} for r in rows])


@app.get("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # VULN 2 : injection de commande (shell=True avec entrée utilisateur)
    out = subprocess.run(f"ping -c 1 {host}", shell=True, capture_output=True, text=True)
    return jsonify(output=out.stdout)


if __name__ == "__main__":
    init_db()
    # VULN 3 : mode debug activé et écoute sur toutes les interfaces
    app.run(host="0.0.0.0", port=5000, debug=True)
