from flask import Flask,render_template

app = Flask(__name__)

@app.route('/')
def index():
    listas=["la cebolla","la","six7"]
    wajaja={
        'titulo':'juasjuas',
        'bienvenida':'hola',
        'grupo': listas,
        'n grupo': len(listas)
    }
    return render_template('index.html',data=wajaja)

@app.route('/pipis/<nombre>/<int:edad>')
def pipis(nombre,edad):
    wajaja={
        'titulo': 'pipis',
        'nombre': nombre,
        'edad': edad
    }
    return render_template('pipis.html', data=wajaja)


if __name__ == "__main__":
    app.run(debug=True)
