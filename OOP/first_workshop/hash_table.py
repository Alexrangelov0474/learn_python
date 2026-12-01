from typing import NamedTuple, Any

class Pair(NamedTuple):
    key: Any
    value: Any


class HashTable:
    def __init__(self, capacity = 4):
        self.capacity = capacity
        self._array: list = [None] * self.capacity

    @property
    def array(self):
        return {pair for pair in self._array if pair}


    def hash(self, key):
        return hash(key) % self.capacity

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default


    def __setitem__(self, key, value):
        self._array[self.hash(key)] = Pair(key, value)

    def __getitem__(self, key):
        pair = self._array[self.hash(key)]
        if pair is None:
            raise KeyError(key)
        return pair.value

    def __len__(self):
        return len(self.array)

table = HashTable()
table['name'] = 'Migel'
table['age'] = 25

print(table)
print(table.get('name'))
print(table['age'])
print(len(table))
