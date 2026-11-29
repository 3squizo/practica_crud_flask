from flask import Flask, redirect, url_for, render_template, request, flash, abort
import re
import math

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

@app.route("/carreras/<int:id>")
def detalle_carrera(id):
    carrera = db.obtener_carrera(id)
    if carrera is None:
        abort(404)
    return render_template("carreras/detalle.html", carrera=carrera,
                           estudiantes=db.estudiantes_de_carrera(id))

# Estudiantes

@app.route("/estudiantes")
def listar_estudiantes():
    busqueda = request.args.get("q", "").strip()
    carrera_id = request.args.get("carrera_id", "")
    carrera_id = int(carrera_id) if carrera_id.isdigit() else None
    pagina = request.args.get("pagina", 1, type=int)

    total = db.contar_estudiantes(busqueda, carrera_id)
    total_paginas = max(1, math.ceil(total / db.POR_PAGINA))
    pagina = min(max(pagina, 1), total_paginas)

    estudiantes = db.listar_estudiantes(busqueda, carrera_id, pagina)

    return render_template(
        "estudiantes/lista.html",
        estudiantes=estudiantes,
        carreras=db.listar_carreras(),
        busqueda=busqueda,
        carrera_id=carrera_id,
        pagina=pagina,
        total_paginas=total_paginas,
        total=total,
    )

PATRON_CORREO = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@app.route("/estudiantes/nuevo", methods=["GET", "POST"])
def crear_estudiante():
    carreras = db.listar_carreras()

    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        apellido = request.form["apellido"].strip()
        correo = request.form["correo"].strip()
        carrera_id = request.form.get("carrera_id", "")

        if not nombre or not apellido or not correo:
            flash("Nombre, apellido y correo son obligatorios.", "danger")
        elif len(nombre) > 80 or len(apellido) > 80:
            flash("El nombre y el apellido no pueden tener más de 80 caracteres.", "danger")
        elif len(correo) > 120:
            flash("El correo no puede tener más de 120 caracteres.", "danger")
        elif not PATRON_CORREO.match(correo):
            flash("El correo no tiene un formato válido.", "danger")
        elif not carrera_id.isdigit() or db.obtener_carrera(int(carrera_id)) is None:
            flash("Debe elegir una carrera válida.", "danger")
        elif db.existe_correo(correo):
            flash("Ya existe un estudiante con ese correo.", "danger")
        else:
            db.crear_estudiante(nombre, apellido, correo, int(carrera_id))
            flash("Estudiante creado correctamente.", "success")
            return redirect(url_for("listar_estudiantes"))

        return render_template("estudiantes/form.html", estudiante=request.form,
                               carreras=carreras, titulo="Nuevo estudiante")

    return render_template("estudiantes/form.html", carreras=carreras, titulo="Nuevo estudiante")


@app.route("/estudiantes/<int:id>/editar", methods=["GET", "POST"])
def editar_estudiante(id):
    estudiante = db.obtener_estudiante(id)
    if estudiante is None:
        abort(404)

    carreras = db.listar_carreras()

    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        apellido = request.form["apellido"].strip()
        correo = request.form["correo"].strip()
        carrera_id = request.form.get("carrera_id", "")

        if not nombre or not apellido or not correo:
            flash("Nombre, apellido y correo son obligatorios.", "danger")
        elif len(nombre) > 80 or len(apellido) > 80:
            flash("El nombre y el apellido no pueden tener más de 80 caracteres.", "danger")
        elif len(correo) > 120:
            flash("El correo no puede tener más de 120 caracteres.", "danger")
        elif not PATRON_CORREO.match(correo):
            flash("El correo no tiene un formato válido.", "danger")
        elif not carrera_id.isdigit() or db.obtener_carrera(int(carrera_id)) is None:
            flash("Debe elegir una carrera válida.", "danger")
        elif db.existe_correo(correo, excluir_id=id):
            flash("Ya existe un estudiante con ese correo.", "danger")
        else:
            db.actualizar_estudiante(id, nombre, apellido, correo, int(carrera_id))
            flash("Estudiante actualizado correctamente.", "success")
            return redirect(url_for("listar_estudiantes"))

        return render_template("estudiantes/form.html", estudiante=request.form,
                               carreras=carreras, titulo="Editar estudiante")

    return render_template("estudiantes/form.html", estudiante=estudiante,
                           carreras=carreras, titulo="Editar estudiante")


@app.route("/estudiantes/<int:id>/eliminar", methods=["POST"])
def eliminar_estudiante(id):
    if db.obtener_estudiante(id) is None:
        abort(404)

    db.eliminar_estudiante(id)
    flash("Estudiante eliminado correctamente.", "success")
    return redirect(url_for("listar_estudiantes"))


# pagina de error 

@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)

