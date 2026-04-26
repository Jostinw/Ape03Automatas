from flask import Flask, request, jsonify, send_file
from logic.afd_notacion import AFDNotacion
from logic.afd_transacciones import AFDTransacciones
from logic.afd_cerradura import AFDCerradura
from logic.afnd_telemetria import AFNDTelemetria
from logic.afnd_genetica import AFNDGenetica
from logic.afnd_ecommerce import AFNDEcommerce

app = Flask(__name__)

# Instanciar los automatas
automatas = {
    "afd-notacion": AFDNotacion(),
    "afd-transacciones": AFDTransacciones(),
    "afd-cerradura": AFDCerradura(),
    "afnd-telemetria": AFNDTelemetria(),
    "afnd-genetica": AFNDGenetica(),
    "afnd-ecommerce": AFNDEcommerce()
}

@app.route('/')
def index():
    """Ruta principal para servir el Frontend HTML"""
    return send_file('index.html')

@app.route('/api/info/<tipo>', methods=['GET'])
def info_automata(tipo):
    """Devuelve la informacion formal del automata solicitado"""
    if tipo in automatas:
        return jsonify(automatas[tipo].info_formal())
    return jsonify({"error": "Automata no encontrado"}), 404

@app.route('/api/validar/<tipo>', methods=['POST'])
def validar_secuencia(tipo):
    """Recibe la secuencia en JSON y la valida con el automata correspondiente"""
    if tipo not in automatas:
        return jsonify({"error": "Automata no encontrado"}), 404
        
    datos = request.json.get("secuencia", [])
    resultado = automatas[tipo].validar(datos)
    return jsonify(resultado)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
