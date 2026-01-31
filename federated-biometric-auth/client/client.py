import torch, requests
from client.biometric import enroll_biometric, load_biometric
from client.local_model import load_model, save_model, model_hash
from torch.optim import Adam
from torch.nn import BCELoss

SERVER = "http://127.0.0.1:5000"
CLIENT_ID = input("Enter CLIENT ID (client1/client2/...): ")

from client.biometric import enroll_biometric, load_biometric

def enroll():
    X = enroll_biometric(CLIENT_ID)
    X = torch.tensor(X, dtype=torch.float32)

    model = load_model(CLIENT_ID)
    print("Local model hash BEFORE enroll:", model_hash(model))

    opt = Adam(model.parameters(), lr=0.01)
    loss_fn = BCELoss()
    y = torch.ones((X.shape[0], 1))  # enrolled user = 1

    for _ in range(5):
        opt.zero_grad()
        loss = loss_fn(model(X), y)
        loss.backward()
        opt.step()

    save_model(model, CLIENT_ID)
    print("Local model hash AFTER enroll:", model_hash(model))

def authenticate():
    model = load_model(CLIENT_ID)
    X = torch.tensor(load_biometric(CLIENT_ID), dtype=torch.float32)

    with torch.no_grad():
        confidence = model(X).mean().item()

    print("Authentication confidence:", round(confidence, 4))

    if confidence > 0.8:
        print("AUTH RESULT: AUTHORIZED")
    else:
        print("AUTH RESULT: UNAUTHORIZED")



def send_update():
    model = load_model(CLIENT_ID)
    print("Sending model hash:", model_hash(model))

    weights = {k: v.tolist() for k, v in model.state_dict().items()}
    requests.post(f"{SERVER}/submit/{CLIENT_ID}", json=weights)

from shared.inspect import weight_summary
import copy

def receive_global():
    r = requests.get(f"{SERVER}/global").json()
    model = load_model(CLIENT_ID)

    before = copy.deepcopy(model.state_dict())
    model.load_state_dict({k: torch.tensor(v) for k, v in r["weights"].items()})
    save_model(model, CLIENT_ID)
    after = model.state_dict()

    weight_summary(before, after)


while True:
    print("\n1.Enroll  2.Auth  3.SendUpdate  4.ReceiveGlobal  5.Exit")
    c = input("Choose: ")
    if c == "1": enroll()
    elif c == "2": authenticate()
    elif c == "3": send_update()
    elif c == "4": receive_global()
    else: break
