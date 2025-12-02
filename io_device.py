import pygame

class Pantalla:
    def __init__(self):
        self.lineas = [""]

    def mostrar(self, valor_ascii):
        char = chr(valor_ascii)
        if char == "\n":
            self.lineas.append("")
        else:
            self.lineas[-1] += char

class Teclado:
    def __init__(self):
        self.valor = None

    def capturar(self, eventos):
        for event in eventos:
            if event.type == pygame.KEYDOWN:
                ch = event.unicode if event.unicode else chr(event.key & 0xFF)
                self.valor = ord(ch)
                return True
        return False
