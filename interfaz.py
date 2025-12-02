import pygame
import sys
from configuracion import *
from simulador import Simulador

def draw_text(surface, text, x, y, font, color=(0, 255, 0)):
    for i, line in enumerate(text.split("\n")):
        surface.blit(font.render(line, True, color), (x, y + i * (font.get_height() + 2)))

def run_gui():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
    pygame.display.set_caption("Simulador CPU - RAM - IO")
    font = pygame.font.SysFont("Consolas", FONT_SIZE)
    smallfont = pygame.font.SysFont("Consolas", 14)
    clock = pygame.time.Clock()

    sim = Simulador()

    # Colores
    PANEL_COLOR   = (20, 20, 40)
    BORDER_COLOR  = (0, 180, 255)
    BUTTON_COLOR  = (30, 30, 30)
    BUTTON_BORDER = (0, 255, 180)
    OUTPUT_BG     = (10, 30, 10)
    HIGHLIGHT     = (255, 255, 255)  # COlor de resaltado
    TEXT_COLOR    = (0, 255, 0)

    # Panel de control
    control_panel = pygame.Rect(600, 440, 470, 180)
    btn_width, btn_height = 100, 40
    btn_margin = 20
    btn_run   = pygame.Rect(control_panel.x + btn_margin, control_panel.y + 50, btn_width, btn_height)
    btn_step  = pygame.Rect(control_panel.x + btn_margin + btn_width + btn_margin, control_panel.y + 50, btn_width, btn_height)
    btn_reset = pygame.Rect(control_panel.x + btn_margin + 2*(btn_width + btn_margin), control_panel.y + 50, btn_width, btn_height)

    while True:
        # ------------------ Captura de eventos ------------------
        eventos = pygame.event.get()
        for event in eventos:
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    sim.toggle_running()
                elif event.key == pygame.K_s:
                    sim.pedir_step()
                elif event.key == pygame.K_r:
                    sim.reiniciar()

        # Pasar todos los eventos al teclado
        sim.teclado.capturar(eventos)

        # Botones con mouse
        if pygame.mouse.get_pressed()[0]:
            mx, my = pygame.mouse.get_pos()
            if btn_run.collidepoint(mx, my):
                sim.running = True
            elif btn_step.collidepoint(mx, my):
                sim.pedir_step()
            elif btn_reset.collidepoint(mx, my):
                sim.reiniciar()

        # ------------------ Ejecutar ciclo CPU ------------------
        sim.ejecutar_ciclo()

        # ------------------ Render GUI ------------------
        screen.fill((5,5,20))

        # CPU Panel
        cpu_panel = pygame.Rect(20, 20, 250, 180)
        pygame.draw.rect(screen, PANEL_COLOR, cpu_panel, border_radius=8)
        pygame.draw.rect(screen, BORDER_COLOR, cpu_panel, 2, border_radius=8)
        draw_text(screen,
                  f"CPU PANEL\nPC: 0x{sim.cpu.PC:02X}\nIR: 0x{sim.cpu.IR:04X}\nAC: 0x{sim.cpu.AC & 0xFFFF:04X}\nFLAG_Z: {sim.cpu.FLAG_Z}\nHalted: {sim.cpu.halted}",
                  cpu_panel.x + 10, cpu_panel.y + 10, font)

        # RAM Panel
        ram_panel = pygame.Rect(290, 20, 780, 400)
        pygame.draw.rect(screen, PANEL_COLOR, ram_panel, border_radius=8)
        pygame.draw.rect(screen, BORDER_COLOR, ram_panel, 2, border_radius=8)
        draw_text(screen, "RAM MEMORY", ram_panel.x + 10, ram_panel.y + 10, font)

        line_height = 18
        padding_x = 10
        lines_per_col = (ram_panel.height - 40) // line_height
        cols = (min(32, sim.ram.size) + lines_per_col - 1) // lines_per_col
        col_width = (ram_panel.width - 20) // cols

        for i in range(min(32, sim.ram.size)):
            val = sim.ram.leer(i)
            col = i // lines_per_col
            row = i % lines_per_col
            x = ram_panel.x + padding_x + col * col_width
            y = ram_panel.y + 40 + row * line_height

            # TODO: Resaltar la celda accedida
            if i == sim.cpu.last_addr_accessed:
                pygame.draw.rect(screen, HIGHLIGHT, (x-2, y-2, col_width-4, line_height), border_radius=4)

            draw_text(screen, f"0x{i:02X}: 0x{val & 0xFFFF:04X}", x, y, smallfont, TEXT_COLOR)

        # Control Panel
        pygame.draw.rect(screen, PANEL_COLOR, control_panel, border_radius=8)
        pygame.draw.rect(screen, BORDER_COLOR, control_panel, 2, border_radius=8)
        draw_text(screen, "CONTROL PANEL", control_panel.x + 10, control_panel.y + 10, font)
        for btn, text in zip([btn_run, btn_step, btn_reset], ["RUN", "STEP", "RESET"]):
            pygame.draw.rect(screen, BUTTON_COLOR, btn, border_radius=6)
            pygame.draw.rect(screen, BUTTON_BORDER, btn, 2, border_radius=6)
            draw_text(screen, text, btn.x + 20, btn.y + 10, font)

        # Pantalla simulada
        disp_panel = pygame.Rect(20, control_panel.y, 550, 180)
        pygame.draw.rect(screen, OUTPUT_BG, disp_panel, border_radius=6)
        pygame.draw.rect(screen, (0, 255, 0), disp_panel, 2, border_radius=6)
        draw_text(screen, "SIMULATED DISPLAY", disp_panel.x + 10, disp_panel.y + 10, font)
        for i, linea in enumerate(sim.pantalla.lineas[-20:]):
            screen.blit(smallfont.render(linea, True, (0, 255, 0)), (disp_panel.x + 10, disp_panel.y + 40 + i*18))

        pygame.display.flip()
        clock.tick(5)
