import pygame
import random
from reactivex import Subject, operators as ops
from config import *
from cat import Cat
from item import Item
from game_manager import GameManager

class CatGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Hungry Cat Game 🐱")
        self.clock = pygame.time.Clock()

        try:
            self.bg_image = pygame.image.load(BG_IMAGE_PATH)
            self.bg_image = pygame.transform.scale(
                self.bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT)
            )
            self.use_bg_image = True
        except:
            self.use_bg_image = False

        self.cat = Cat()
        self.items = []
        self.game_manager = GameManager()

        self.key_press_subject = Subject()
        self.mouse_move_subject = Subject()
        self.item_spawn_subject = Subject()
        self.collision_subject = Subject()

        self.spawn_timer = 0
        self.setup_reactive_streams()

    def setup_reactive_streams(self):
        self.key_press_subject.subscribe(
            on_next=lambda key: self.handle_key_input(key)
        )

        self.mouse_move_subject.subscribe(
            on_next=lambda mouse_x: self.cat.move_to_mouse(mouse_x)
            if USE_MOUSE_CONTROL else None
        )

        self.item_spawn_subject.subscribe(
            on_next=lambda item: self.items.append(item)
        )

        self.collision_subject.pipe(
            ops.filter(
                lambda collision:
                collision['item'].is_good and not collision['item'].is_bomb
            )
        ).subscribe(
            on_next=lambda collision:
            self.game_manager.add_score(GOOD_FOOD_POINT)
        )

        self.collision_subject.pipe(
            ops.filter(
                lambda collision:
                not collision['item'].is_good and not collision['item'].is_bomb
            )
        ).subscribe(
            on_next=lambda collision:
            self.game_manager.take_damage(BAD_ITEM_DAMAGE)
        )

        self.collision_subject.pipe(
            ops.filter(lambda collision: collision['item'].is_bomb)
        ).subscribe(
            on_next=lambda collision:
            self.game_manager.instant_game_over()
        )

        self.game_manager.score_subject.subscribe(on_next=lambda score: None)
        self.game_manager.hp_subject.subscribe(on_next=lambda hp: None)

    def handle_key_input(self, key):
        if not USE_MOUSE_CONTROL:
            if key == pygame.K_LEFT:
                self.cat.move(-1)
            elif key == pygame.K_RIGHT:
                self.cat.move(1)

        if key == pygame.K_r and self.game_manager.game_over:
            self.restart_game()

    def spawn_item(self):
        x = random.randint(0, SCREEN_WIDTH - ITEM_SIZE)

        if random.random() < BOMB_SPAWN_CHANCE:
            new_item = Item(x, is_good=False, is_bomb=True)
        else:
            is_good = random.choice([True, True, True, False])
            new_item = Item(x, is_good, is_bomb=False)

        self.item_spawn_subject.on_next(new_item)

    def check_collisions(self):
        for item in self.items[:]:
            if not item.caught:
                if (
                    self.cat.mouth_rect.colliderect(item.rect)
                    and self.cat.mouth_open
                ):
                    item.caught = True

                    self.collision_subject.on_next({
                        'item': item,
                        'cat': self.cat
                    })

                    self.items.remove(item)

    def update(self, dt):
        if self.game_manager.game_over:
            self.game_manager.update_game_over_animation(dt)
            return

        self.cat.check_nearby_items(self.items)
        self.cat.update(dt)

        for item in self.items[:]:
            item.update()
            if item.is_off_screen():
                self.items.remove(item)

        self.spawn_timer += dt
        if self.spawn_timer >= ITEM_SPAWN_RATE:
            self.spawn_item()
            self.spawn_timer = 0

        self.check_collisions()

    def draw(self):
        if self.use_bg_image:
            self.screen.blit(self.bg_image, (0, 0))
        else:
            self.screen.fill(BG_COLOR)

        for item in self.items:
            item.draw(self.screen)

        self.cat.draw(self.screen)
        self.game_manager.draw_ui(self.screen)
        pygame.display.flip()

    def restart_game(self):
        self.items.clear()
        self.cat = Cat()
        self.game_manager.reset()
        self.spawn_timer = 0

    def run(self):
        running = True

        while running:
            dt = self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    self.key_press_subject.on_next(event.key)

                if event.type == pygame.MOUSEMOTION and USE_MOUSE_CONTROL:
                    self.mouse_move_subject.on_next(event.pos[0])

            self.update(dt)
            self.draw()

        pygame.quit()

if __name__ == "__main__":
    game = CatGame()
    game.run()
