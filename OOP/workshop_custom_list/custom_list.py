from copy import deepcopy


class CustomList:
    def __init__(self, *args):
        self.__data = list(args)

    def append(self, el):
        self.__data.append(el)
        return self.__data

    def get_elements(self):
        return self.__data

    def remove(self, index):
        return self.__data.pop(index)

    def get(self, index):
        return self.__data[index]

    def extend(self, iterable):
        self.__data.extend(iterable)
        return self.__data

    def insert(self, index, el):
        self.__data.insert(index, el)
        return self.__data

    def pop(self):
        return self.__data.pop()

    def clear(self):
        self.__data.clear()

    def index(self, value):
        return self.__data.index(value)

    def count(self,value):
        return self.__data.count(value)

    def reverse(self):
        return list(reversed(self.__data))

    def copy(self):
        return deepcopy(self.__data)