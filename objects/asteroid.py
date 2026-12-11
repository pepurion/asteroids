import pygame
import random

from constants import *
from objects.circleshape import CircleShape
from objects.debris import Debris
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        for i in range(self.radius // 2):
            debris = Debris(self.position.x, self.position.y, self.radius)

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        new_asteroids = [
            Asteroid(self.position.x, self.position.y, new_radius),
            Asteroid(self.position.x, self.position.y, new_radius)
        ]

        new_asteroids[0].velocity = self.velocity.rotate(random.uniform(20, 50)) * 1.2
        new_asteroids[1].velocity = self.velocity.rotate(random.uniform(-20, -50)) * 1.2
