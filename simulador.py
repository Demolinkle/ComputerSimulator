from cpu import CPU
from memoria import MemoriaRAM, cargar_programa
from io_device import Pantalla, Teclado
from configuracion import RAM_SIZE

class Simulador:
    def __init__(self, programa="programa.txt"):
        self.ram = MemoriaRAM(RAM_SIZE)
        cargar_programa(programa, self.ram)
        self.pantalla = Pantalla()
        self.teclado = Teclado()
        self.cpu = CPU(self.ram, self.teclado, self.pantalla)
        self.running = False
        self.single_step_requested = False

    def reiniciar(self, programa="programa.txt"):
        self.__init__(programa)

    def pedir_step(self):
        "Ejecutar un solo ciclo de CPU"
        self.single_step_requested = True

    def toggle_running(self):
        "Cambiar entre continua y a paso"
        self.running = not self.running

    def ejecutar_ciclo(self):
        "Ejecuta un ciclo dependiendo del estado"
        if self.cpu.halted:
            return

        if self.running or self.single_step_requested:
            if self.cpu.waiting_for_input:
                if self.teclado.valor is not None:
                    self.cpu.AC = self.teclado.valor
                    self.cpu.waiting_for_input = False
                    self.teclado.valor = None
                    self.cpu.PC = (self.cpu.PC + 1) % self.cpu.ram.size
            else:
                self.cpu.run_cycle()

            if self.single_step_requested:
                self.single_step_requested = False
                self.running = False 
