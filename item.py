import pygame
import random
from config import *

class Item:
    def __init__(self, x, is_good, is_bomb=False):
        self.x = x
        self.y = -ITEM_SIZE
        self.is_good = is_good
        self.is_bomb = is_bomb

        if is_bomb:
            self.emoji = BOMB_ITEM
        elif is_good:
            self.emoji = random.choice(GOOD_FOODS)
        else:
            self.emoji = random.choice(BAD_ITEMS)

        try:
            image_path = ITEM_IMAGES.get(self.emoji)
            self.image = pygame.image.load(image_path)
            self.image = pygame.transform.scale(
                self.image, (ITEM_SIZE, ITEM_SIZE)
            )
            self.use_image = True
        except:
            self.image = None
            self.use_image = False

        self.speed = ITEM_FALL_SPEED + random.uniform(-0.5, 1.0)
        self.rect = pygame.Rect(self.x, self.y, ITEM_SIZE, ITEM_SIZE)
        self.caught = False

    def update(self):
        if not self.caught:
            self.y += self.speed
            self.rect.y = int(self.y)

    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT

    def draw(self, screen):
        if not self.caught:
            if self.use_image and self.image:
                screen.blit(self.image, (int(self.x), int(self.y)))
            else:
                item_colors = {
                    '🐟': (100, 180, 255),
                    '🍗': (200, 150, 100),
                    '🥚': (255, 255, 200),
                    '🥕': (255, 140, 50),
                    '🍎': (255, 80, 80),
                    '🦴': (220, 220, 220),
                    '🥫': (180, 180, 180),
                    '🍾': (100, 200, 100),
                    '💣': (50, 50, 50),
                }

                color = item_colors.get(self.emoji, (200, 200, 200))
                center_x = int(self.x + ITEM_SIZE // 2)
                center_y = int(self.y + ITEM_SIZE // 2)
                radius = ITEM_SIZE // 2

                pygame.draw.circle(
                    screen, (0, 0, 0),
                    (center_x, center_y), radius + 2
                )
                pygame.draw.circle(
                    screen, color,
                    (center_x, center_y), radius
                )

                if self.is_bomb:
                    pygame.draw.circle(
                        screen, (255, 0, 0),
                        (center_x, center_y), 6
                    )
                    pygame.draw.line(
                        screen, (255, 255, 0),
                        (center_x, center_y - 8),
                        (center_x, center_y - 12), 2
                    )
                elif self.is_good:
                    pygame.draw.circle(
                        screen, (255, 255, 255),
                        (center_x, center_y), 4
                    )
                else:
                    pygame.draw.line(
                        screen, (255, 0, 0),
                        (center_x - 5, center_y - 5),
                        (center_x + 5, center_y + 5), 3
                    )
                    pygame.draw.line(
                        screen, (255, 0, 0),
                        (center_x + 5, center_y - 5),
                        (center_x - 5, center_y + 5), 3
                    )
