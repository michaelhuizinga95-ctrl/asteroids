from circleshape import *
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
         super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            asteroid1_velocity = self.velocity.rotate(random_angle)
            asteroid1_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid2_velocity = self.velocity.rotate(-random_angle)
            asteroid2_radius = self.radius - ASTEROID_MIN_RADIUS

            asteroid1 = Asteroid(self.position.x, self.position.y, asteroid1_radius)
            asteroid2 = Asteroid(self.position.x, self.position.y, asteroid2_radius)

            asteroid1.velocity = asteroid1_velocity * 1.2
            asteroid2.velocity = asteroid2_velocity * 1.2
