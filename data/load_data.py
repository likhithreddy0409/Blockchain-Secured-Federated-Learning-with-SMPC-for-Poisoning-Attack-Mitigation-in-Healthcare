from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
import numpy as np

def load_and_split():
    data = load_breast_cancer()
    X, y = data.data, data.target

    # Shuffle & split into 3 clients
    X1, X_temp, y1, y_temp = train_test_split(X, y, test_size=0.66, random_state=1)
    X2, X3, y2, y3 = train_test_split(X_temp, y_temp, test_size=0.5, random_state=1)

    return (X1, y1), (X2, y2), (X3, y3)
