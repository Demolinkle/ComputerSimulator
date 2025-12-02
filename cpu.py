class CPU:
    def __init__(self, ram, teclado, pantalla):
        self.ram = ram
        self.teclado = teclado
        self.pantalla = pantalla
        self.last_addr_accessed = None  # Esto es para el resaltado, sigue sin funcionar
        self.reset()

    def reset(self):
        self.PC = 0         # Program Counter
        self.IR = 0         # Instruction Register
        self.AC = 0         # Accumulator
        self.FLAG_Z = 0     # Zero Flag
        self.halted = False
        self.waiting_for_input = False
        self.last_addr_accessed = None

    def run_cycle(self):
        if self.halted:
            return

        self.IR = self.ram.leer(self.PC)
        opcode = (self.IR >> 12) & 0xF
        operand = self.IR & 0xFFF

        # IN
        if opcode == 0x7:
            self.waiting_for_input = True
            if self.teclado.valor is not None:
                self.AC = self.teclado.valor
                self.teclado.valor = None
                self.waiting_for_input = False
                self.PC += 1
            return

        elif opcode == 0x1:         # LOAD
            self.AC = self.ram.leer(operand)
            self.last_addr_accessed = operand

        elif opcode == 0x2:         # STORE
            self.ram.escribir(operand, self.AC)
            self.last_addr_accessed = operand

        elif opcode == 0x3:         # ADD
            self.AC = (self.AC + self.ram.leer(operand)) & 0xFFFF
            self.last_addr_accessed = operand

        elif opcode == 0x4:         # SUB
            self.AC = (self.AC - self.ram.leer(operand)) & 0xFFFF
            self.last_addr_accessed = operand

        elif opcode == 0x5:         # JUMP
            self.PC = operand
            return

        elif opcode == 0x6:         # JZ
            if self.FLAG_Z:
                self.PC = operand
                return

        elif opcode == 0x8:         # OUT
            self.pantalla.mostrar(self.AC)

        elif opcode == 0x9:         # LOADI
            self.AC = operand

        elif opcode == 0xF:         # HALT
            self.halted = True

        # Actualizar FLAG_Z
        self.FLAG_Z = int(self.AC == 0)

        # Incrementar PC si no es JUMP, JZ o IN
        if opcode not in (0x5, 0x6, 0x7):
            self.PC += 1