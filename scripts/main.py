from flask import Flask, render_template, request, flash, send_file
import os
from traducir_word import traducir_docx  # Asegúrate de que esta función exista en traducir_word.py

# Ruta absoluta a la carpeta templates
template_path = os.path.join(os.path.dirname(__file__), "templates")

app = Flask(__name__, template_folder=template_path)
app.secret_key = "clave_super_secreta"

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        archivo = request.files.get("file")
        if not archivo or archivo.filename == "":
            flash("No se seleccionó ningún archivo")
        else:
            try:
                ruta_traducida = traducir_docx(archivo)
                return send_file(
                    ruta_traducida,
                    as_attachment=True,
                    download_name="traducido.docx",
                    mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
            except Exception as e:
                flash(f"Error al traducir: {str(e)}")
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

