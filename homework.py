import pygame

pygame.init()

width = 500
height = 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Color Change on Hit")

clock = pygame.time.Clock()

class Box(pygame.sprite.Sprite):
    def __init__(self, color, height, width, x, y, vx, vy):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.velocity = [vx, vy]
        self.normal_color = color
        self.edge_color = (255, 255, 0)
        self.corner_color = (255, 0, 255)

    def update(self):
        self.rect.move_ip(self.velocity)
        hit_x = False
        hit_y = False

        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            hit_x = True

        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            hit_y = True

        if hit_x and hit_y:
            self.image.fill(self.corner_color)
        elif hit_x or hit_y:
            self.image.fill(self.edge_color)
        else:
            self.image.fill(self.normal_color)

all_sprites = pygame.sprite.Group()

box1 = Box((0, 200, 255), 50, 50, 60, 80, 4, 3)
box2 = Box((0, 255, 120), 50, 50, 200, 150, -3, 4)
box3 = Box((255, 100, 100), 50, 50, 300, 250, 5, -4)

all_sprites.add(box1, box2, box3)

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    all_sprites.update()
    screen.fill((20, 20, 20))
    all_sprites.draw(screen)
    pygame.display.flip()

pygame.quit()
