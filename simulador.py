from cpu import CPU
from memoria import MemoriaRAM, load_program
from io_device import Output, Input
from configuracion import RAM_SIZE

class Simulador:
    def __init__(self, program="programa.txt"):
        self.ram = MemoriaRAM(RAM_SIZE)
        load_program(program, self.ram)
        self.output = Output()
        self.input = Input()
        self.cpu = CPU(self.ram, self.input, self.output)
        self.running = False
        self.single_step_requested = False

    def restart(self, program="programa.txt"):
        self.__init__(program)

    def toggle_running(self):
        self.running = not self.running

    def ask_step(self):
        self.single_step_requested = True

    def update(self):
        if self.cpu.halted:
            return

        if self.running or self.single_step_requested:
            self.cpu.run_cycle()

            if self.single_step_requested:
                self.single_step_requested = False
                self.running = False
