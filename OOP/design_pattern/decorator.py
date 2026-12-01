from abc import ABC, abstractmethod


class DataSource(ABC):
    @abstractmethod
    def writeData(self, data):
        pass

    @abstractmethod
    def readData(self) -> str:
        pass


class FileDataSource(DataSource):
    def __init__(self, filename):
        self._file = filename

    def writeData(self, data):
        with open(self._file, 'w') as file:
            file.write(data + '\n')

    def readData(self) -> str:
        with open(self._file, 'r') as file:
            return file.read()


class EncryptionDecorator(DataSource):
    def __init__(self, wrapee: DataSource):
        self._wrapee = wrapee

    def writeData(self, data):
        encrypted_data = self._encrypt(data)
        self._wrapee.writeData(encrypted_data)

    def readData(self) -> str:
        encrypted_data = self._wrapee.readData()
        return self._decrypt(encrypted_data)


    def _encrypt(self, data):
        return ''.join(chr(ord(c) + 1) for c in data)

    def _decrypt(self, data):
        return ''.join(chr(ord(c) - 1) for c in data)

data_src = FileDataSource('test.txt')
data_src.writeData('Hello Amino')
print('Data from file: ', data_src.readData())

encrypted_data_src = EncryptionDecorator(data_src)
encrypted_data_src.writeData('Hello Amigo')
print('Crypted data: ', data_src.readData())
print('Decrypted data: ', encrypted_data_src.readData())