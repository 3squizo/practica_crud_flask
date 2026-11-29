from flask import Flask, redirect, url_for, render_template
import db

app = Flask(__name__)

@app.route("/")
def inicio():
    return redirect(url_for("listar_carreras"))

@app.route("/carreras")
def listar_carreras():
    return render_template("carreras/lista.html", carreras=db.listar_carreras())

if __name__ == "__main__":
    app.run(debug=True)