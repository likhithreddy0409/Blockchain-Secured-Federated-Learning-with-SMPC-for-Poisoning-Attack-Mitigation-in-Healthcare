import numpy as np

def apply_poisoning(update, strength=3):
    """
    Simulates model poisoning attack
    """
    return update * -strength


def add_smpc_noise(update, sigma=0.05):
    """
    Simulates SMPC privacy noise
    """
    noise = np.random.normal(0, sigma, update.shape)
    return update + noise
