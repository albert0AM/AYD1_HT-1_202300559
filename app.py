from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "cancion_favorita": "Apaga la Luz - Jesse Baez",
        "nombre": "Douglas Alberto Aju Muciac"
        
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)