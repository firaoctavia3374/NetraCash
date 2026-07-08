class StabilityFilter:
    def __init__(self, threshold=5):
        self.threshold = threshold
        self.last_label = None
        self.counter = 0

    def update(self, label):
        if label == self.last_label:
            self.counter += 1
        else:
            self.last_label = label
            self.counter = 1

        if self.counter >= self.threshold:
            return True
        return False