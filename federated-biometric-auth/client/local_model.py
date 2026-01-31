import torch, os, hashlib
from shared.model import BiometricModel

def model_path(client_id):
    return f"client/storage/{client_id}/local_model.pt"

def load_model(client_id):
    model = BiometricModel()
    path = model_path(client_id)
    if os.path.exists(path):
        model.load_state_dict(torch.load(path))
    return model

def save_model(model, client_id):
    os.makedirs(f"client/storage/{client_id}", exist_ok=True)
    torch.save(model.state_dict(), model_path(client_id))

def model_hash(model):
    data = b"".join(v.cpu().numpy().tobytes() for v in model.state_dict().values())
    return hashlib.sha256(data).hexdigest()
