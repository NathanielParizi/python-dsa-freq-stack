class FreqStack:
    """Pop the most frequent value, breaking ties by the most recent push."""
    def __init__(self):
        self.count = {}
        self.groups = []

    def push(self, value):
        frequency = self.count.get(value, 0) + 1
        self.count[value] = frequency
        if len(self.groups) < frequency:
            self.groups.append([])
        self.groups[frequency - 1].append(value)

    def pop(self):
        group = self.groups[-1]
        value = group.pop()
        if not group:
            self.groups.pop()
        self.count[value] -= 1
        if not self.count[value]:
            del self.count[value]
        return value
