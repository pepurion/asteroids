import pygame
import random

from constants import *


class Debris(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float = 0, life_seconds: float = 0.8, size: float = 12, speed: float = 50, rotation_speed: float = 250) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.move_direction = random.randint(0, 359)
        self.position: pygame.Vector2 = pygame.Vector2(x, y) + pygame.Vector2(0, radius).rotate(self.move_direction)
        self.velocity = pygame.Vector2(0, 1).rotate(self.move_direction) * speed * (random.random() + 0.5)
        self.size = size
        self.rotation = random.randint(0, 359)
        self.rotation_speed = rotation_speed
        self.life = life_seconds

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.line(
            screen, 
            "white", 
            self.position - pygame.Vector2(0, 1).rotate(self.rotation) * (self.size / 2), 
            self.position + pygame.Vector2(0, 1).rotate(self.rotation) * (self.size / 2), 
            LINE_WIDTH
        )

    def update(self, dt: float) -> None:
        if self.life < 0:
            self.kill()
        self.life -= dt

        self.rotation += self.rotation_speed * dt
        self.position += self.velocity * dt

