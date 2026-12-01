from abc import ABC, abstractmethod


class Light:
    def on(self):
        print('The light is ON!')

    def off(self):
        print('The light is OFF!')


class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

class LightOnCommand(Command):
    def __init__(self, light: Light):
        self._light = light

    def execute(self):
        self._light.on()

class LightOffCommand(Command):
    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.off()

class RemoteControl:
    def __init__(self):
        self.command = {}

    def set_command(self, button, command):
        self.command[button] = command

    def press_button(self, button):
        self.command[button].execute()

light = Light()
light_on = LightOnCommand(light)
light_off = LightOffCommand(light)

remoter = RemoteControl()
remoter.set_command('ON', light_on)
remoter.set_command('OFF', light_off)

remoter.press_button('ON')
remoter.press_button('OFF')