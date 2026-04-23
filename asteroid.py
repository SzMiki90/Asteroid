from constants import LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init_(x, y, radius)

    def draw(self):
        pygame.draw.circle(surface, "white", position, radius, LINE_WIDTH)

    def update(self):
        self.velocity += (self.velocity * dt)