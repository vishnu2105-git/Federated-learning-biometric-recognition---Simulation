import torch
import os
from shared.model import BiometricModel

CLIENT_ID = input("Enter client id to tamper (e.g. client1): ")

MODEL_PATH = f"client/storage/{CLIENT_ID}/local_model.pt"

if not os.path.exists(MODEL_PATH):
    print("❌ Local model not found. Enroll first.")
    exit()

model = BiometricModel()
model.load_state_dict(torch.load(MODEL_PATH))

print("⚠️ Tampering local model weights...")

# corrupt weights
for param in model.parameters():
    noise = torch.randn_like(param) * 0.8
    param.data += noise

torch.save(model.state_dict(), MODEL_PATH)

print("✅ Model tampered successfully")
print("Try authenticating now.")
