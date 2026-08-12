import pygame
import random
pygame.init()
sprite_colorchange_event = pygame.USEREVENT + 1
traffic_signal_event = pygame.USEREVENT + 2
BLUE = pygame.Color("blue")
RED = pygame.Color("red")
YELLOW = pygame.Color("yellow")
GREEN = pygame.Color("green")
BLACK = pygame.Color("black")
WHITE = pygame.Color("white")
class Car(pygame.sprite.Sprite):
    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [2, 0]
    def update(self):
        self.rect.move_ip(self.velocity)
        if self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            pygame.event.post(
                pygame.event.Event(sprite_colorchange_event)
            )
            pygame.event.post(
                pygame.event.Event(traffic_signal_event)
            )
        if self.rect.left <= 0:
            self.velocity[0] = -self.velocity[0]
    def changecolor(self):
        self.image.fill(random.choice([BLUE, YELLOW, WHITE]))
car = Car(WHITE, 20, 40)
car.rect.x = 50
car.rect.y = 190
all_sprite_list = pygame.sprite.Group()
all_sprite_list.add(car)
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Signal")
signal_color = RED
exit = False
while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == sprite_colorchange_event:
            car.changecolor()
        elif event.type == traffic_signal_event:
            if signal_color == RED:
                signal_color = GREEN
            elif signal_color == GREEN:
                signal_color = YELLOW
            else:
                signal_color = RED
    all_sprite_list.update()
    screen.fill(BLACK)
    pygame.draw.rect(screen, pygame.Color("grey"), (0, 150, 500, 100))
    pygame.draw.circle(screen, signal_color, (450, 80), 25)
    all_sprite_list.draw(screen)
    pygame.display.flip()
pygame.quit()