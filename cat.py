import pygame
import math
from config import *

class Cat:
    def __init__(self):
        self.x = SCREEN_WIDTH // 2 - CAT_WIDTH // 2
        self.y = CAT_Y_POSITION

        self.width = CAT_WIDTH
        self.height = CAT_HEIGHT

        self.mouth_open = False

        try:
            self.image_closed = pygame.image.load(CAT_IMAGE_CLOSED)
            self.image_open = pygame.image.load(CAT_IMAGE_OPEN)

            self.image_closed = pygame.transform.scale(
                self.image_closed, (self.width, self.height)
            )
            self.image_open = pygame.transform.scale(
                self.image_open, (self.width, self.height)
            )

            self.use_images = True
        except:
            self.use_images = False

        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

        self.mouth_rect = pygame.Rect(
            self.x + 25,
            self.y + 60,
            self.width - 50,
            35
        )

    def move_to_mouse(self, mouse_x):
        target_x = mouse_x - self.width // 2
        self.x += (target_x - self.x) * 0.3

        if self.x < 0:
            self.x = 0
        if self.x > SCREEN_WIDTH - self.width:
            self.x = SCREEN_WIDTH - self.width

        self.rect.x = int(self.x)
        self.mouth_rect.x = int(self.x) + 25
        self.mouth_rect.y = int(self.y) + 60

    def move(self, direction):
        self.x += direction * CAT_SPEED

        if self.x < 0:
            self.x = 0
        if self.x > SCREEN_WIDTH - self.width:
            self.x = SCREEN_WIDTH - self.width

        self.rect.x = int(self.x)
        self.mouth_rect.x = int(self.x) + 25
        self.mouth_rect.y = int(self.y) + 60

    def check_nearby_items(self, items):
        self.mouth_open = False

        for item in items:
            if not item.caught:
                cat_center_x = self.x + self.width // 2
                cat_center_y = self.y + self.height // 2
                item_center_x = item.x + item.rect.width // 2
                item_center_y = item.y + item.rect.height // 2

                distance = math.sqrt(
                    (cat_center_x - item_center_x) ** 2 +
                    (cat_center_y - item_center_y) ** 2
                )

                if distance < MOUTH_OPEN_DISTANCE:
                    self.mouth_open = True
                    break

    def update(self, dt):
        pass

    def draw(self, screen):
        if self.use_images:
            if self.mouth_open:
                screen.blit(self.image_open, (int(self.x), int(self.y)))
            else:
                screen.blit(self.image_closed, (int(self.x), int(self.y)))
        else:
            self.draw_pixel_art(screen)

    def draw_pixel_art(self, screen):
        pixel_size = 8
        base_x = int(self.x)
        base_y = int(self.y)

        peach = (255, 200, 150)
        dark_peach = (230, 170, 120)
        white = (255, 255, 255)
        black = (0, 0, 0)
        red = (200, 50, 50)

        outline_pixels = [
            (1,0), (2,0), (7,0), (8,0),
            (0,1), (3,1), (6,1), (9,1),
            (0,2), (9,2), (0,3), (9,3),
            (0,4), (9,4), (0,5), (9,5),
            (0,6), (9,6), (0,7), (9,7),
            (0,8), (9,8), (0,9), (9,9),
            (0,10), (9,10),
            (0,11), (1,11), (2,11), (3,11),
            (4,11), (5,11), (6,11), (7,11),
            (8,11), (9,11)
        ]

        for px, py in outline_pixels:
            pygame.draw.rect(
                screen, black,
                (base_x + px * pixel_size,
                 base_y + py * pixel_size,
                 pixel_size, pixel_size)
            )

        ear_left = [(1,1), (2,1), (1,2), (2,2)]
        for px, py in ear_left:
            pygame.draw.rect(
                screen, peach,
                (base_x + px * pixel_size,
                 base_y + py * pixel_size,
                 pixel_size, pixel_size)
            )

        ear_right = [(7,1), (8,1), (7,2), (8,2)]
        for px, py in ear_right:
            pygame.draw.rect(
                screen, peach,
                (base_x + px * pixel_size,
                 base_y + py * pixel_size,
                 pixel_size, pixel_size)
            )

        for row in range(2, 6):
            for col in range(1, 9):
                pygame.draw.rect(
                    screen, peach,
                    (base_x + col * pixel_size,
                     base_y + row * pixel_size,
                     pixel_size, pixel_size)
                )

        pygame.draw.rect(
            screen, black,
            (base_x + 2 * pixel_size,
             base_y + 3 * pixel_size,
             pixel_size, pixel_size)
        )
        pygame.draw.rect(
            screen, black,
            (base_x + 7 * pixel_size,
             base_y + 3 * pixel_size,
             pixel_size, pixel_size)
        )

        if self.mouth_open:
            mouth_pixels = [
                (3,6), (4,6), (5,6), (6,6),
                (2,7), (3,7), (4,7), (5,7),
                (6,7), (7,7),
                (3,8), (4,8), (5,8), (6,8)
            ]
            for px, py in mouth_pixels:
                pygame.draw.rect(
                    screen, red,
                    (base_x + px * pixel_size,
                     base_y + py * pixel_size,
                     pixel_size, pixel_size)
                )
        else:
            mouth_pixels = [(3,7), (4,7), (5,7), (6,7)]
            for px, py in mouth_pixels:
                pygame.draw.rect(
                    screen, dark_peach,
                    (base_x + px * pixel_size,
                     base_y + py * pixel_size,
                     pixel_size, pixel_size)
                )

        belly = [
            (2,9), (3,9), (4,9), (5,9), (6,9), (7,9),
            (1,10), (2,10), (3,10), (4,10),
            (5,10), (6,10), (7,10), (8,10)
        ]
        for px, py in belly:
            pygame.draw.rect(
                screen, white,
                (base_x + px * pixel_size,
                 base_y + py * pixel_size,
                 pixel_size, pixel_size)
            )
