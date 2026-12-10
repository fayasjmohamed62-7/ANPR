class DeduplicationEngine:

    def __init__(self):
        self.seen = set()

    def is_duplicate(self, identifier):
        return identifier in self.seen

    def register(self, identifier):
        self.seen.add(identifier)

    def clear(self):
        self.seen.clear()