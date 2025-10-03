class Incrementer:
    def __init__(self, by: int):
        self._value: int = 0
        self._by: int = by

    def increment(self):
        self._value += self._by
        return self._value
