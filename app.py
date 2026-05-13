from flask import Flask, jsonify
from flask_cors import CORS

from swarm_engine import SwarmEngine

app = Flask(__name__)

CORS(app)

engine = SwarmEngine()

@app.route("/battle")

def battle():

    engine.update()

    return jsonify(
        engine.get_state()
    )

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )