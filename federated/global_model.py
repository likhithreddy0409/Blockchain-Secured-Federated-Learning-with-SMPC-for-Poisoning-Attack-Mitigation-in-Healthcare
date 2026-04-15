import numpy as np
from sklearn.linear_model import LogisticRegression

class GlobalModel:
    def __init__(self):
        self.model = LogisticRegression()

    def train(self, X, y):
        self.model.fit(X, y)

    def get_weights(self):
        return self.model.coef_

    def set_weights(self, weights):
        self.model.coef_ = weights
