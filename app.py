from flask import Flask, redirect, url_for, render_template, request, flash, abort

import db

app = Flask(__name__)
app.secret_key = "clave_secreta_practica"


@app.route("/")
def inicio():
    return redirect(url_for("listar_carreras"))

@app.route("/carreras")
def listar_carreras():
    return render_template("carreras/lista.html", carreras=db.listar_carreras())

@app.route("/carreras/nueva", methods=["GET", "POST"])
def crear_carrera():
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        descripcion = request.form["descripcion"].strip()

        if not nombre:
            flash("El nombre es obligatorio.", "danger")
        elif len(nombre) > 100:
            flash("El nombre no puede tener más de 100 caracteres.", "danger")
        elif len(descripcion) > 255:
            flash("La descripción no puede tener más de 255 caracteres.", "danger")
        elif db.existe_nombre_carrera(nombre):
            flash("Ya existe una carrera con ese nombre.", "danger")
        else:
            db.crear_carrera(nombre, descripcion)
            flash("Carrera creada correctamente.", "success")
            return redirect(url_for("listar_carreras"))

        return render_template("carreras/form.html", carrera=request.form, titulo="Nueva carrera")

    return render_template("carreras/form.html", titulo="Nueva carrera")   


@app.route("/carreras/<int:id>/editar", methods=["GET", "POST"])
def editar_carrera(id):
    carrera = db.obtener_carrera(id)
    if carrera is None:
        abort(404)

    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        descripcion = request.form["descripcion"].strip()

        if not nombre:
            flash("El nombre es obligatorio.", "danger")
        elif len(nombre) > 100:
            flash("El nombre no puede tener más de 100 caracteres.", "danger")
        elif len(descripcion) > 255:
            flash("La descripción no puede tener más de 255 caracteres.", "danger")
        elif db.existe_nombre_carrera(nombre, excluir_id=id):
            flash("Ya existe una carrera con ese nombre.", "danger")
        else:
            db.actualizar_carrera(id, nombre, descripcion)
            flash("Carrera actualizada correctamente.", "success")
            return redirect(url_for("listar_carreras"))

        return render_template("carreras/form.html", carrera=request.form, titulo="Editar carrera")

    return render_template("carreras/form.html", carrera=carrera, titulo="Editar carrera")

@app.route("/carreras/<int:id>/eliminar", methods=["POST"])
def eliminar_carrera(id):
    carrera = db.obtener_carrera(id)
    if carrera is None:
        abort(404)

    if db.contar_estudiantes_de_carrera(id) > 0:
        flash("No se puede eliminar: la carrera tiene estudiantes inscritos.", "warning")
    else:
        db.eliminar_carrera(id)
        flash("Carrera eliminada correctamente.", "success")

    return redirect(url_for("listar_carreras"))







if __name__ == "__main__":
    app.run(debug=True)

