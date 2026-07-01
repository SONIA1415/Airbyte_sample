from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/inventory", methods=["GET"])
def inventory():
    return jsonify([
        {"id": 1, "product": "Laptop", "stock": 10},
        {"id": 2, "product": "Mouse", "stock": 50},
        {"id": 3, "product": "Keyboard", "stock": 20}
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)