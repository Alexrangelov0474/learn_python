from typing import NamedTuple, Any

class Pair(NamedTuple):
    key: Any
    value: Any


class HashTable:
    def __init__(self, capacity = 4):
        self.capacity = capacity
        self._array: list = [None] * self.capacity

    @property
    def capacity(self):
        return self.__capacity

    @capacity.setter
    def capacity(self, value):
        if value < 1:
            raise ValueError('Capacity must be a positive number')
        self.__capacity = value

    @property
    def array(self):
        return {pair for pair in self._array if pair}
    @property
    def _keys(self):
        return {pair.key for pair in self.array}
    @property
    def _values(self):
        return [pair.value for pair in self.array]

    def keys(self):
        return self._keys

    def values(self):
        return self._values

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

    def __contains__(self, key):
        try:
            self[key]
        except KeyError:
            return False
        else:
            return True

    def __iter__(self):
        yield from self._keys

    def __delitem__(self, key):
        if key in self:
            self._array[self.hash(key)] = None
        else:
            raise KeyError(key)

    def __str__(self):
        pairs = []
        for key, value in self.array:
            pairs.append(f'{key!r}: {value!r}')
        return '{' + ', '.join(pairs) + '}'


table = HashTable()
table['name'] = 'Migel'
table['age'] = 25

print(table)
print(table.get('name'))
print(table['age'])
print(len(table))

print('name' in table)
for el in table:
    print(el)

del table['age']
print()
