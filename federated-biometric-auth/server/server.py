from flask import Flask, request, jsonify
import copy

from server.aggregator import federated_average
from server.global_model import load_global, save_global, global_hash
from server.utils import summarize_weight_changes

app = Flask(__name__)

# store client updates for current round
client_updates = {}

# load global model from disk (or initialize new)
global_model = load_global()


# -------------------------------
# receive client update
# -------------------------------
@app.route("/submit/<client_id>", methods=["POST"])
def submit(client_id):
    client_updates[client_id] = request.json
    print(f"✅ Received update from {client_id}")
    return jsonify({"status": "received", "client": client_id})


# -------------------------------
# trigger federated learning round
# -------------------------------
@app.route("/federated-round", methods=["POST"])
def federated_round():
    global global_model

    if not client_updates:
        return jsonify({
            "status": "failed",
            "reason": "no client updates received"
        }), 400

    # ----- snapshot BEFORE -----
    before_state = copy.deepcopy(global_model.state_dict())
    before_hash = global_hash(global_model)

    # ----- aggregate -----
    updates = list(client_updates.values())
    new_weights = federated_average(updates)
    global_model.load_state_dict(new_weights)
    save_global(global_model)

    # ----- snapshot AFTER -----
    after_state = global_model.state_dict()
    after_hash = global_hash(global_model)

    # ----- summarize changes -----
    weight_changes = summarize_weight_changes(before_state, after_state)

    participating_clients = list(client_updates.keys())
    client_updates.clear()

    print("🌍 Federated round completed")
    print("   Participants:", participating_clients)
    print("   Hash before :", before_hash)
    print("   Hash after  :", after_hash)

    return jsonify({
        "status": "success",
        "message": "Federated round completed",
        "participants": participating_clients,
        "global_model": {
            "hash_before": before_hash,
            "hash_after": after_hash
        },
        "weight_changes": weight_changes
    })


# -------------------------------
# get global model
# -------------------------------
@app.route("/global", methods=["GET"])
def global_model_data():
    return jsonify({
        "hash": global_hash(global_model),
        "weights": {k: v.tolist() for k, v in global_model.state_dict().items()}
    })


if __name__ == "__main__":
    app.run(port=5000)
