import pygame

class Output:
    def __init__(self):
        self.lineas = [""]

    def show(self, value_ascii):
        char = chr(value_ascii)

        if char == "\n":
            self.lineas.append("")
        elif value_ascii >= 32:  # Ignorar control chars salvo \n
            self.lineas[-1] += char

    def get_text(self):
        return "\n".join(self.lineas)

class Input:
    def __init__(self):
        self.value = None

    def capture(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                ch = event.unicode if event.unicode else chr(event.key & 0xFF)
                self.value = ord(ch)
                return True
        return False
