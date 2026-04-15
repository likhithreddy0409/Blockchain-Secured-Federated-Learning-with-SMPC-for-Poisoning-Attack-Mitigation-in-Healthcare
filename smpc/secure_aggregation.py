import numpy as np

def generate_shares(update, n=3):
    shares = []
    for _ in range(n-1):
        share = np.random.randn(*update.shape)
        shares.append(share)
    final_share = update - sum(shares)
    shares.append(final_share)
    return shares

def reconstruct(shares):
    return sum(shares)
