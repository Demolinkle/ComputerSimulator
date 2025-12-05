class MemoriaRAM:
    def __init__(self, size):
        self.size = size
        self.ram = [0]*size

    def read(self, addr):
        return self.ram[addr]

    def write(self, addr, val):
        self.ram[addr] = val & 0xFFFF  # 16 bits
        
def load_program(filename, memoria):
    with open(filename, "r") as f:
        lines = [l.strip() for l in f if l.strip()]
    i = 0
    mem_index = 0
    while i < len(lines):
        opcode = int(lines[i])
        operand = int(lines[i+1])
        memoria.write(mem_index, (opcode<<12) | operand)
        i += 2
        mem_index += 1
