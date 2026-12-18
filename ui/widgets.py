import pygame
from config import *

class Button:
    def __init__(self, rect, text, action, font, active=False):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.action = action
        self.font = font
        self.active = active

    def draw(self, surface, colors, mouse_pos):
        color = colors["button_active"] if self.active else colors["button"]
        if self.rect.collidepoint(mouse_pos) and not self.active:
            color = colors["button_hover"]
        pygame.draw.rect(surface, color, self.rect, border_radius=7)
        label = self.font.render(self.text, True, colors["text"])
        surface.blit(label, label.get_rect(center=self.rect.center))

    def clicked(self, pos):
        return self.rect.collidepoint(pos)
