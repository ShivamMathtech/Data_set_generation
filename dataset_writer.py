import json

class DatasetWriter:

    def __init__(self):
        self.data = []

    def add(self, item):
        self.data.append(item)

    def save(self, path):
        with open(path, "w") as f:
            json.dump(self.data, f, indent=2)