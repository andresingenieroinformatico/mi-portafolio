from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/proyectos')
def proyectos():
    with open('data/proyectos.json', 'r', encoding='utf-8') as f:
        proyectos = json.load(f)
    return render_template('proyectos.html', proyectos=proyectos)

@app.route('/habilidades')
def habilidades():
    return render_template('habilidades.html')

@app.route('/experiencia')
def experiencia():
    return render_template('experiencia.html')

@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True)
