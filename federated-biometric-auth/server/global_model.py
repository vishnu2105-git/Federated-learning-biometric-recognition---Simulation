import torch, os, hashlib
from shared.model import BiometricModel

PATH = "server/storage/global_model.pt"

def load_global():
    model = BiometricModel()
    if os.path.exists(PATH):
        model.load_state_dict(torch.load(PATH))
    return model

def save_global(model):
    torch.save(model.state_dict(), PATH)

def global_hash(model):
    data = b"".join(v.cpu().numpy().tobytes() for v in model.state_dict().values())
    return hashlib.sha256(data).hexdigest()
