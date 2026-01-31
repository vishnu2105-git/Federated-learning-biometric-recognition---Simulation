import torch

def federated_average(client_updates):
    avg = {}
    for k in client_updates[0]:
        avg[k] = torch.mean(
            torch.stack([torch.tensor(c[k]) for c in client_updates]),
            dim=0
        )
    return avg
