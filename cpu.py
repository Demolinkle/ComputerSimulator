class CPU:
    def __init__(self, ram, input_device, output_device):
        self.ram = ram
        self.input = input_device
        self.output = output_device
        self.last_addr_accessed = None
        self.reset()

    def reset(self):
        self.PC = 0               # Program Counter
        self.IR = 0               # Instruction Register
        self.AC = 0               # Acumulador
        self.FLAG_Z = 0           # Zero flag
        self.halted = False
        self.waiting_for_input = False
        self.last_addr_accessed = None

    def fetch(self):
        self.IR = self.ram.read(self.PC)
        self.last_addr_accessed = self.PC      # ← ESTA LÍNEA ERA LA QUE FALTABA
        self.PC = (self.PC + 1) % self.ram.size


    def execute(self):
        opcode = (self.IR >> 12) & 0xF
        operand = self.IR & 0xFFF

        if self.waiting_for_input:
            if self.input.value is not None:
                self.AC = self.input.value
                self.input.value = None
                self.waiting_for_input = False
                self.FLAG_Z = int(self.AC == 0)
            return

        if opcode == 0x1:                     # LOAD
            self.AC = self.ram.read(operand)
            self.last_addr_accessed = operand

        elif opcode == 0x2:                   # STORE
            self.ram.write(operand, self.AC)
            self.last_addr_accessed = operand

        elif opcode == 0x3:                   # ADD
            self.AC = (self.AC + self.ram.read(operand)) & 0xFFFF
            self.last_addr_accessed = operand

        elif opcode == 0x4:                   # SUB
            self.AC = (self.AC - self.ram.read(operand)) & 0xFFFF
            self.last_addr_accessed = operand

        elif opcode == 0x5:                   # JUMP
            self.PC = operand % self.ram.size
            return

        elif opcode == 0x6:                   # JZ
            if self.FLAG_Z:
                self.PC = operand % self.ram.size
                return

        elif opcode == 0x7:                   # IN
            self.waiting_for_input = True
            return

        elif opcode == 0x8:                   # OUT
            self.output.show(self.AC)

        elif opcode == 0x9:                   # LOADI
            self.AC = operand

        elif opcode == 0xF:                   # HALT
            self.halted = True
            return

        # Actualizar flag Z
        self.FLAG_Z = int(self.AC == 0)

    def run_cycle(self):
        if self.halted:
            return

        if self.waiting_for_input:
            self.execute()
            return

        self.fetch()
        self.execute()
