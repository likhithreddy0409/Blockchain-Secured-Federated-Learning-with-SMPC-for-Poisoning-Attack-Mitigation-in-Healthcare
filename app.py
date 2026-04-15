from flask import Flask, render_template, jsonify
import numpy as np
import random, time, hashlib

from utils.poisoning import apply_poisoning, add_smpc_noise
from utils.reputation import ReputationManager

app = Flask(__name__)


blockchain = []

def create_block(data):
    prev_hash = blockchain[-1]["hash"] if blockchain else "0"
    block = {
        "index": len(blockchain) + 1,
        "time": time.time(),
        "data": data,
        "prev": prev_hash
    }
    block["hash"] = hashlib.sha256(str(block).encode()).hexdigest()
    blockchain.append(block)


NUM_CLIENTS = 3
DIM = 5
round_no = 0

clean_acc = []
poisoned_acc = []

rep_manager = ReputationManager(NUM_CLIENTS)

def client_update(malicious=False):
    update = np.random.randn(DIM)
    if malicious:
        update = apply_poisoning(update)
    return add_smpc_noise(update)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")
@app.route("/model_weights")
def model_weights():
    rounds = list(range(1, 11))
    weight_norms = [2.8, 2.6, 2.55, 2.4, 2.35, 2.3, 2.25, 2.2, 2.18, 2.15]

    return {
        "rounds": rounds,
        "weights": weight_norms
    }

@app.route("/train")
def train():
    global round_no
    round_no += 1

    updates = []
    norms = []

    for i in range(NUM_CLIENTS):
        malicious = True if i == 2 else False
        upd = client_update(malicious)
        norms.append(np.linalg.norm(upd))
        updates.append(upd)

   
    rep_manager.update(norms)
    weights = rep_manager.get_weights()

   
    global_model = np.zeros(DIM)
    for u, w in zip(updates, weights):
        global_model += u * w

    
    clean_acc.append(round(random.uniform(0.85, 0.95), 3))
    poisoned_acc.append(round(random.uniform(0.70, 0.82), 3))

    create_block(global_model.tolist())

    return jsonify({
        "round": round_no,
        "norms": [round(n,3) for n in norms],
        "reputation": [round(r,3) for r in rep_manager.scores],
        "clean_acc": clean_acc,
        "poisoned_acc": poisoned_acc,
        "blocks": len(blockchain),
        "hash": blockchain[-1]["hash"]
    })

if __name__ == "__main__":
    app.run(debug=True)
