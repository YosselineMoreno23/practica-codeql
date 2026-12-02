import ipaddress
import sqlite3
import subprocess
from flask import Flask, abort, request

app = Flask(__name__)

@app.route("/usuario")
def obtener_usuario():
    username = request.args.get("username", "")
    with sqlite3.connect("usuarios.db") as conn:
        cursor = conn.cursor()
        query = "SELECT * FROM users WHERE username = ?"
        cursor.execute(query, (username,))
        return str(cursor.fetchall())

@app.route("/ping")
def hacer_ping():
    ip = request.args.get("ip", "")
    try:
        ip_valida = str(ipaddress.ip_address(ip))
    except ValueError:
        abort(400, description="Dirección IP inválida")

    try:
        resultado = subprocess.check_output(
            ["ping", "-c", "1", ip_valida],
            shell=False,
            timeout=5
        )
        return resultado
    except subprocess.CalledProcessError:
        return "No se pudo alcanzar el host", 502

if __name__ == "__main__":
    app.run(debug=False)
