import numpy as np

def robust_aggregate(updates, threshold=5.0):
    clipped_updates = []
    for update in updates:
        norm = np.linalg.norm(update)
        if norm > threshold:
            update = (threshold / norm) * update
        clipped_updates.append(update)
    return np.mean(clipped_updates, axis=0)
