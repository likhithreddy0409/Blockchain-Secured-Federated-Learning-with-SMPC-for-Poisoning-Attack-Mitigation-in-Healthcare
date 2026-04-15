from clients.client_base import train_local
import numpy as np

def train_malicious(X, y, global_weights=None):
    update = train_local(X, y, global_weights)
    return update * 8   
