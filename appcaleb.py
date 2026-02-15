from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    seleccion = None
    if request.method == 'POST':
        seleccion = request.form.get('opcion')
    return render_template('index.html', seleccion=seleccion)

if __name__ == '__main__':
    app.run(debug=True)
