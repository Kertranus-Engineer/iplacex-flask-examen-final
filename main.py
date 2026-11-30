"""Aplicación Flask del examen final de Programación Web - Iplacex.

Inicio -> dos ejercicios mediante formularios HTML.
Ejercicio 1: cálculo de tarros de pintura y descuento según edad.
Ejercicio 2: comprobación de dos usuarios de ejemplo, sin sesión real.
"""
from flask import Flask, render_template, request

from logica import calcular_compra, pesos, validar_entero, verificar_usuario

app = Flask(__name__)
app.jinja_env.filters["pesos"] = pesos


@app.get("/")
def inicio():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    error = None
    resultado = None
    valores = {"nombre": "", "edad": "", "cantidad": ""}
    if request.method == "POST":
        valores = {
            "nombre": request.form.get("nombre", "").strip(),
            "edad": request.form.get("edad", "").strip(),
            "cantidad": request.form.get("cantidad", "").strip(),
        }
        try:
            edad = validar_entero(valores["edad"], "la edad", 0)
            cantidad = validar_entero(valores["cantidad"], "la cantidad de tarros", 1)
            resultado = calcular_compra(valores["nombre"], edad, cantidad)
        except ValueError as exc:
            error = str(exc)
    return render_template("ejercicio1.html", error=error, resultado=resultado, valores=valores)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    error = None
    resultado = None
    usuario = ""
    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        clave = request.form.get("contrasena", "")
        # Cualquier combinación que no sea juan/admin o pepe/user (incluidos
        # campos vacíos) muestra el mensaje del enunciado.
        resultado = verificar_usuario(usuario, clave)
        if resultado is None:
            error = "Usuario o contraseña incorrectos"
    return render_template("ejercicio2.html", usuario=usuario, error=error, resultado=resultado)


@app.get("/instrucciones")
def instrucciones():
    """Cuarta página complementaria: ayuda breve para usar ambos formularios."""
    return render_template("instrucciones.html")


@app.errorhandler(404)
def no_encontrado(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    # Solo acceso local, sin exponer un servidor de desarrollo a Internet.
    app.run(host="127.0.0.1", port=5000, debug=False)
