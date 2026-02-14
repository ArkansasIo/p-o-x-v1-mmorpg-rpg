# GUI client stub (PySide6 or pygame)
def start_gui():
    print("Starting POX MMORPG GUI...")
    import pygame
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("POX MMORPG Client")
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((0, 0, 0))
        pygame.display.flip()
    pygame.quit()

import pygame

WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 120, 255)
GRAY = (200, 200, 200)

CLASSES = ["Guardian", "Berserker", "Duelist", "Ranger", "Arcanist", "Warlock", "Cleric", "Sage", "Engineer"]
RACES = ["Human", "Dwarf", "Elf", "Orc", "Gnome", "Fae", "Lizardkin", "Undead", "Construct"]
PARTS = {
    'head': ["Alpha", "Beta", "Gamma"],
    'body': ["Core", "Shell", "Frame"],
    'tail': ["Spike", "Fin", "Stinger"]
}

class Button:
    def __init__(self, rect, text, callback):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.callback = callback
    def draw(self, screen, font):
        pygame.draw.rect(screen, GRAY, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)
        txt = font.render(self.text, True, BLACK)
        screen.blit(txt, (self.rect.x + 10, self.rect.y + 10))
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
            self.callback()

class POXGUI:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("POX MMORPG Client")
        self.font = pygame.font.SysFont(None, 32)
        self.state = 'menu'
        self.buttons = []
        self.character_name = ''
        self.character_class = CLASSES[0]
        self.character_race = RACES[0]
        self.companion_parts = {'head': PARTS['head'][0], 'body': PARTS['body'][0], 'tail': PARTS['tail'][0]}
        self.setup_menu()
    def setup_menu(self):
        self.buttons = [
            Button((300, 200, 200, 50), "Create Character", self.goto_character_creation),
            Button((300, 270, 200, 50), "Build Companion", self.goto_companion_builder),
            Button((300, 340, 200, 50), "Inventory", self.goto_inventory),
            Button((300, 410, 200, 50), "World", self.goto_world),
            Button((300, 480, 200, 50), "Combat", self.goto_combat),
            Button((300, 550, 200, 50), "Quit", self.quit)
        ]
    def goto_character_creation(self):
        self.state = 'character_creation'
        self.buttons = [
            Button((300, 500, 200, 50), "Back", self.setup_menu)
        ]
    def goto_companion_builder(self):
        self.state = 'companion_builder'
        self.buttons = [
            Button((300, 550, 200, 50), "Back", self.setup_menu)
        ]
    def goto_inventory(self):
        self.state = 'inventory'
        self.buttons = [
            Button((300, 500, 200, 50), "Back", self.setup_menu)
        ]
    def goto_world(self):
        self.state = 'world'
        self.buttons = [
            Button((300, 500, 200, 50), "Back", self.setup_menu)
        ]
    def goto_combat(self):
        self.state = 'combat'
        self.buttons = [
            Button((300, 500, 200, 50), "Back", self.setup_menu)
        ]
    def quit(self):
        pygame.quit()
        exit()
    def draw(self):
        self.screen.fill(WHITE)
        if self.state == 'menu':
            title = self.font.render("POX MMORPG Main Menu", True, BLUE)
            self.screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))
            for btn in self.buttons:
                btn.draw(self.screen, self.font)
        elif self.state == 'character_creation':
            title = self.font.render("Character Creation", True, BLUE)
            self.screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))
            name_label = self.font.render("Name: " + self.character_name, True, BLACK)
            self.screen.blit(name_label, (300, 200))
            class_label = self.font.render("Class: " + self.character_class, True, BLACK)
            self.screen.blit(class_label, (300, 250))
            race_label = self.font.render("Race: " + self.character_race, True, BLACK)
            self.screen.blit(race_label, (300, 300))
            for btn in self.buttons:
                btn.draw(self.screen, self.font)
        elif self.state == 'companion_builder':
            title = self.font.render("Companion Builder", True, BLUE)
            self.screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))
            for i, part in enumerate(['head', 'body', 'tail']):
                part_label = self.font.render(f"{part.capitalize()}: {self.companion_parts[part]}", True, BLACK)
                self.screen.blit(part_label, (300, 150 + 50 * i))
            for btn in self.buttons:
                btn.draw(self.screen, self.font)
        elif self.state == 'inventory':
            title = self.font.render("Inventory (stub)", True, BLUE)
            self.screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))
            for btn in self.buttons:
                btn.draw(self.screen, self.font)
        elif self.state == 'world':
            title = self.font.render("World (stub)", True, BLUE)
            self.screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))
            for btn in self.buttons:
                btn.draw(self.screen, self.font)
        elif self.state == 'combat':
            title = self.font.render("Combat (stub)", True, BLUE)
            self.screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))
            for btn in self.buttons:
                btn.draw(self.screen, self.font)
    def handle_event(self, event):
        if self.state == 'character_creation':
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    self.character_name = self.character_name[:-1]
                elif event.key == pygame.K_RETURN:
                    pass  # Save character
                elif event.key == pygame.K_TAB:
                    self.character_class = CLASSES[(CLASSES.index(self.character_class) + 1) % len(CLASSES)]
                elif event.key == pygame.K_LSHIFT:
                    self.character_race = RACES[(RACES.index(self.character_race) + 1) % len(RACES)]
                else:
                    self.character_name += event.unicode
        elif self.state == 'companion_builder':
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_TAB:
                    # Cycle head
                    self.companion_parts['head'] = PARTS['head'][(PARTS['head'].index(self.companion_parts['head']) + 1) % len(PARTS['head'])]
                elif event.key == pygame.K_LSHIFT:
                    # Cycle body
                    self.companion_parts['body'] = PARTS['body'][(PARTS['body'].index(self.companion_parts['body']) + 1) % len(PARTS['body'])]
                elif event.key == pygame.K_LCTRL:
                    # Cycle tail
                    self.companion_parts['tail'] = PARTS['tail'][(PARTS['tail'].index(self.companion_parts['tail']) + 1) % len(PARTS['tail'])]
        for btn in self.buttons:
            btn.handle_event(event)
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                self.handle_event(event)
            self.draw()
            pygame.display.flip()
        pygame.quit()

def start_gui():
    pygame.init()
    gui = POXGUI()
    gui.run()
