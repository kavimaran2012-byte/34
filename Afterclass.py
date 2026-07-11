import pygame
import sys

# 1. Initialize Pygame and Screen Dimensions
pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Controllable Sprites Example")

# Define Colors
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)
RED = (255, 50, 50)

# 2. Define the Controllable Player Sprite Class
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # Create a blue rectangular surface for the sprite
        self.image = pygame.Surface((50, 50))
        self.image.fill(BLUE)
        # Fetch the rectangle object that handles dimensions and positions
        self.rect = self.image.get_rect()
        self.rect.center = (200, 300)
        self.speed = 5

    def update(self):
        # Fetch all keys currently pressed down
        keys = pygame.key.get_pressed()
        
        # Horizontal controls
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
            
        # Vertical controls
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

        # Screen boundaries check to keep player inside the frame
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

# 3. Define the Static Obstacle Sprite Class
class Obstacle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # Create a red rectangular surface
        self.image = pygame.Surface((60, 60))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.center = (600, 300)

# 4. Instantiate Sprites and Create Group
player = Player()
obstacle = Obstacle()

# Sprite Group to manage and render all sprites together
all_sprites = pygame.sprite.Group()
all_sprites.add(player)
all_sprites.add(obstacle)

# Game Loop Setup
clock = pygame.time.Clock()
running = True

# 5. Main Game Loop
while running:
    # Handle event queue (e.g., clicking the 'X' button)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update state of all sprites (triggers player movement logic)
    all_sprites.update()

    # Clear screen with white background before drawing
    screen.fill(WHITE)

    # Draw all sprites onto the screen surface
    all_sprites.draw(screen)

    # Refresh screen contents
    pygame.display.flip()

    # Enforce standard 60 Frames Per Second (FPS)
    clock.tick(60)

# Safely close down Pygame window
pygame.quit()
sys.exit()
