from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    respuesta = ""
    if request.method == "POST":
        opcion = request.form.get("opcion")
        if opcion == "bien":
            respuesta = "🍆"
        elif opcion == "culo":
            respuesta = "Ya caché ya"
        elif opcion == "therian":
            respuesta = "😕"
    return render_template("index.html", respuesta=respuesta)

# ======= Esta parte es para Render =======
import os
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))  # Render asigna el puerto automáticamente
    app.run(debug=True, host="0.0.0.0", port=port)
