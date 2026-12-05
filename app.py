from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "almbum_favorito": "Omakase - Alvarito Diaz",
        "nombre": "Douglas Alberto Aju Mucia"
        
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)