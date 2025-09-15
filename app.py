
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        try:
            n1 = float(request.form["nota1"])
            n2 = float(request.form["nota2"])
            n3 = float(request.form["nota3"])
            asistencia = float(request.form["asistencia"])

            promedio = (n1 + n2 + n3) / 3
            estado = "APROBADO" if promedio >= 40 and asistencia >= 75 else "REPROBADO"

            return render_template("resultado.html",
                                   titulo="Resultado Ejercicio 1",
                                   resultado=f"Promedio: {promedio:.1f} → {estado}")
        except Exception as e:
            return render_template("resultado.html",
                                   titulo="Error",
                                   resultado="⚠️ Ingrese valores válidos.")
    return render_template("ejercicio1.html")

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        nombres = [request.form["nombre1"], request.form["nombre2"], request.form["nombre3"]]
        mayor = max(nombres, key=len)
        largo = len(mayor)
        return render_template("resultado.html",
                               titulo="Resultado Ejercicio 2",
                               resultado=f"El nombre con más caracteres es: {mayor}.\nEl nombre tiene: {largo} caracteres.")
    return render_template("ejercicio2.html")


if __name__ == "__main__":
    app.run(debug=True)
