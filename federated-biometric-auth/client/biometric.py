import numpy as np
import os

def biometric_path(client_id):
    return f"client/storage/{client_id}/biometric.npy"

def enroll_biometric(client_id, samples=50):
    os.makedirs(f"client/storage/{client_id}", exist_ok=True)
    X = np.random.rand(samples, 128)
    np.save(biometric_path(client_id), X)
    return X

def load_biometric(client_id):
    return np.load(biometric_path(client_id))
