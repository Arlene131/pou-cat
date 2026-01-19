import pygame
from reactivex import Subject
from config import *

class GameManager:
    def __init__(self):
        self.score = 0
        self.hp = INITIAL_HP
        self.game_over = False

        self.score_subject = Subject()
        self.hp_subject = Subject()
        self.game_over_subject = Subject()

        self.font = pygame.font.Font(None, FONT_SIZE)

        self.game_over_timer = 0
        self.game_over_scale = 1.0

        try:
            self.heart_image = pygame.image.load(HEART_IMAGE_PATH)
            self.heart_image = pygame.transform.scale(self.heart_image, (30, 30))
            self.use_heart_image = True
        except:
            self.use_heart_image = False

        try:
            self.game_over_image_original = pygame.image.load(GAME_OVER_IMAGE_PATH)
            original_width = self.game_over_image_original.get_width()
            original_height = self.game_over_image_original.get_height()
            new_width = 400
            new_height = int((new_width / original_width) * original_height)
            self.game_over_image_original = pygame.transform.scale(
                self.game_over_image_original, (new_width, new_height)
            )
            self.game_over_base_width = new_width
            self.game_over_base_height = new_height
            self.use_game_over_image = True
        except:
            self.use_game_over_image = False

    def add_score(self, points):
        self.score += points
        self.score_subject.on_next(self.score)

    def take_damage(self, damage):
        self.hp -= damage
        self.hp_subject.on_next(self.hp)

        if self.hp <= 0:
            self.game_over = True
            self.game_over_subject.on_next(True)

    def instant_game_over(self):
        self.hp = 0
        self.game_over = True
        self.game_over_subject.on_next(True)

    def reset(self):
        self.score = 0
        self.hp = INITIAL_HP
        self.game_over = False
        self.game_over_timer = 0
        self.game_over_scale = 1.0

    def update_game_over_animation(self, dt):
        if self.game_over:
            import math
            self.game_over_timer += dt / 1000.0
            pulse = math.sin(self.game_over_timer * 3)
            self.game_over_scale = 1.0 + (pulse * 0.15)

    def draw_ui(self, screen):
        score_text = self.font.render(
            f"Score: {self.score}", True, (100, 100, 100)
        )
        screen.blit(score_text, (20, 20))

        hp_label = self.font.render("HP:", True, (100, 100, 100))
        screen.blit(hp_label, (SCREEN_WIDTH - 180, 20))

        for i in range(self.hp):
            heart_x = SCREEN_WIDTH - 130 + (i * 35)

            if self.use_heart_image:
                screen.blit(self.heart_image, (heart_x, 22))
            else:
                pygame.draw.rect(
                    screen, (255, 50, 50),
                    (heart_x, 25, 25, 25),
                    border_radius=3
                )

        if self.game_over:
            if self.use_game_over_image:
                scaled_width = int(
                    self.game_over_base_width * self.game_over_scale
                )
                scaled_height = int(
                    self.game_over_base_height * self.game_over_scale
                )

                scaled_image = pygame.transform.scale(
                    self.game_over_image_original,
                    (scaled_width, scaled_height)
                )

                go_x = (SCREEN_WIDTH - scaled_width) // 2
                go_y = (SCREEN_HEIGHT - scaled_height) // 2

                screen.blit(scaled_image, (go_x, go_y))
            else:
                game_over_text = self.font.render(
                    "GAME OVER!", True, (255, 0, 0)
                )
                text_rect = game_over_text.get_rect(
                    center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
                )
                screen.blit(game_over_text, text_rect)
