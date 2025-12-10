import pygame
import random


pygame.init()

class Game:
    def __init__(self):
        self.WIDTH = 1200
        self.HEIGHT = 800

        self.CELL_SIZE = 20
        self.WALL_THICK = self.CELL_SIZE
        self.OBSTACLE_THICK = self.CELL_SIZE
        self.PLAYER_SIZE = self.CELL_SIZE
        self.ENEMY_SIZE = self.CELL_SIZE

        self.BG_COLOR = (12, 18, 40)
        self.STAR_COLOR = (100, 160, 255)
        self.WALL_COLOR = (100, 100, 100)
        self.OBSTACLE_COLOR = (100, 100, 200)
        self.PLAYER_COLOR = (200, 200, 200)
        self.ENEMY_COLOR = (255, 0, 0)

        self.PLAYER_SPEED = 5
        self.ENEMY_SPEED = 2
        self.SONGS_FOLDER = 'songs/'
        self.current_music = None
        self.game_over = False

        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption('Python Game')
        self.clock = pygame.time.Clock()

        self.player = pygame.Rect(
            self.WIDTH // 2,
            self.HEIGHT // 2,
            self.PLAYER_SIZE,
            self.PLAYER_SIZE
        )

        self.enemy = pygame.Rect(100, 100, self.ENEMY_SIZE, self.ENEMY_SIZE)

        self.stars = self.generate_stars(255)
        self.walls = self.create_walls()
        self.obstacles = self.create_obstacles()

    def generate_stars(self, n):
        stars = []
        for _ in range(n):
            x = random.randint(0, self.WIDTH - 1)
            y = random.randint(0, self.HEIGHT - 1)
            r = random.choice([1, 1, 2])
            brightness = random.randint(120, 255)
            delta = random.choice([-1, 1])

            stars.append([x, y, r, brightness, delta])
        return stars

    def draw_background(self):
        self.screen.fill(self.BG_COLOR)

        for star in self.stars:
            x, y, r, brightness, delta = star
            brightness += delta

            if brightness >= 255:
                brightness = 255
                delta = -1
            elif brightness <= 120:
                brightness = 120
                delta = 1
            
            star[3] = brightness
            star[4] = delta

            color = (brightness, brightness, 255)
            pygame.draw.circle(self.screen, color, (x, y), r)
    
    def create_walls(self):
        t = self.WALL_THICK
        return [
            pygame.Rect(0, 0, self.WIDTH, t), # top
            pygame.Rect(0, self.HEIGHT - t, self.WIDTH, t), # bottom
            pygame.Rect(0, 0, t, self.HEIGHT), # left
            pygame.Rect(self.WIDTH - t, 0, t, self.HEIGHT), # right
        ]
    
    def draw_walls(self):
        for w in self.walls:
            pygame.draw.rect(self.screen, self.WALL_COLOR, w)
    
    def create_obstacles(self):
        t = self.OBSTACLE_THICK
        return [
            pygame.Rect(self.WIDTH // 6, self.HEIGHT // 6, self.WIDTH * 2 // 3, t),
            pygame.Rect(self.WIDTH // 4, self.HEIGHT // 3, self.WIDTH // 2, t),
            pygame.Rect(self.WIDTH // 4, self.HEIGHT * 2 // 3, self.WIDTH // 2, t),
            pygame.Rect(self.WIDTH // 6, self.HEIGHT * 5 // 6, self.WIDTH * 2 // 3, t),
            pygame.Rect(self.WIDTH // 10, t * 4, t, self.HEIGHT - 160),
            pygame.Rect(self.WIDTH - 140, t * 4, t, self.HEIGHT - 160),
        ]
    
    def draw_obstacles(self):
        for o in self.obstacles:
            pygame.draw.rect(self.screen, self.OBSTACLE_COLOR, o)

    def draw_player(self):
        pygame.draw.rect(self.screen, self.PLAYER_COLOR, self.player)
    
    def draw_enemy(self):
        pygame.draw.rect(self.screen, self.ENEMY_COLOR, self.enemy)
    
    def move_enemy(self):
        if not self.game_over:
            dx = self.player.x - self.enemy.x
            dy = self.player.y - self.enemy.y

            dist = max(1, (dx * dx + dy * dy) ** 0.5)

            self.enemy.x += self.ENEMY_SPEED * dx / dist
            self.enemy.y += self.ENEMY_SPEED * dy / dist
    
    def move_player(self):
        if not self.game_over:
            old_x = self.player.x
            old_y = self.player.y

            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                self.player.x -= self.PLAYER_SPEED
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.player.x += self.PLAYER_SPEED
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                self.player.y -= self.PLAYER_SPEED
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                self.player.y += self.PLAYER_SPEED

            if self.check_collision_with_obstacles():
                self.player.x = old_x
                self.player.y = old_y
    
    def check_collision_with_walls(self):
        for w in self.walls:
            if self.player.colliderect(w):
                return True
        return False
    
    def check_collision_with_obstacles(self):
        for o in self.obstacles:
            if self.player.colliderect(o):
                return True
        return False
    
    def check_collision_with_enemy(self):
        if self.player.colliderect(self.enemy):
            return True
        return False
    
    def draw_game_over(self):
        font = pygame.font.Font(None, 120)
        text = font.render('GAME OVER', True, (255, 50, 50))
        rect = text.get_rect(center=(self.WIDTH // 2, self.HEIGHT // 2 - 10))
        self.screen.blit(text, rect)

        font2 = pygame.font.Font(None, 40)
        text2 = font2.render('Press R to Restart / ESC to Quit', True, (200, 200, 200))
        rect2 = text2.get_rect(center=(self.WIDTH // 2, self.HEIGHT // 2 + 50))
        self.screen.blit(text2, rect2)
    
    def handle_game_over_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            self.reset_game()
        if keys[pygame.K_ESCAPE]:
            pygame.quit()
            exit()
    
    def reset_game(self):
        self.player.x = self.WIDTH // 2
        self.player.y = self.HEIGHT // 2

        self.enemy.x = 100
        self.enemy.y = 100

        self.game_over = False
    
    def game_songs(self):
        if not self.game_over:
            if self.current_music != 'start':
                self.current_music = 'start'
                pygame.mixer.music.load(f"{self.SONGS_FOLDER}/game_start.mp3")
                pygame.mixer.music.play(-1)
        else:
            if self.current_music != 'game_over':
                self.current_music = 'game_over'
                pygame.mixer.music.load(f"{self.SONGS_FOLDER}/game_over.mp3")
                pygame.mixer.music.play()
    
    def run(self):
        running = True

        while running:
            self.clock.tick(60)
            self.game_songs()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            
            self.draw_background()
            self.draw_walls()
            self.draw_obstacles()
            self.draw_player()
            self.move_player()
            self.move_enemy()
            self.draw_enemy()

            if self.check_collision_with_walls() or self.check_collision_with_enemy():
                self.game_over = True
            
            if self.game_over:
                self.draw_game_over()
                pygame.display.update()
                self.handle_game_over_input()
            
            pygame.display.update()
        pygame.quit()

if __name__ == '__main__':
    Game().run()