class ReputationManager:
    def __init__(self, num_clients):
        self.scores = [1.0 for _ in range(num_clients)]

    def update(self, norms):
        """
        Penalize abnormal updates
        """
        avg = sum(norms) / len(norms)
        for i, n in enumerate(norms):
            if n > avg * 1.5:   # suspicious
                self.scores[i] *= 0.85
            else:
                self.scores[i] *= 1.02

        # clamp
        self.scores = [min(max(s, 0.1), 2.0) for s in self.scores]

    def get_weights(self):
        total = sum(self.scores)
        return [s / total for s in self.scores]
