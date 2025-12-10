from flask import Flask, request, jsonify

app = Flask(__name__)

# TODO: load your trained model here
model = None


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(force=True)

    # TODO: add real preprocessing + model prediction here
    # For now, return a dummy response
    dummy_prediction = "class_name"
    dummy_confidence = 0.99

    return jsonify({
        "prediction": dummy_prediction,
        "confidence": dummy_confidence,
        "note": "Replace with real model output."
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
