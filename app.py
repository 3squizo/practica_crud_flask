from flask import Flask, redirect, url_for, render_template, request

import db

app = Flask(__name__)

@app.route("/")
def inicio():
    return redirect(url_for("listar_carreras"))

@app.route("/carreras")
def listar_carreras():
    return render_template("carreras/lista.html", carreras=db.listar_carreras())

@app.route("/carreras/nueva", methods=["GET", "POST"])
def crear_carrera():
    if request.method == "POST":
        nombre = request.form["nombre"]
        descripcion = request.form["descripcion"]          # léela igual que nombre
        db.crear_carrera(nombre, descripcion)                        # llama a la función de db.py que inserta la carrera
        return redirect(url_for("listar_carreras"))                 # redirige a listar_carreras
    return render_template("carreras/form.html")    # muestra carreras/form.html






if __name__ == "__main__":
    app.run(debug=True)

