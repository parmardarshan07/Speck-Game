import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SPECK - Absorb the Boredom")
clock = pygame.time.Clock()

# Colors (Soft, glowing aesthetic)
DARK_BG = (10, 12, 18)      # Deep space blue-black
PLAYER_COLOR = (120, 200, 255) # Soft cyan glow
ENEMY_COLOR = (255, 80, 80)    # Warm red
BURST_COLOR = (255, 220, 100)  # Golden satisfaction burst
TEXT_COLOR = (200, 220, 255)

# Player settings
player_x = WIDTH // 2
player_y = HEIGHT // 2
player_radius = 18
player_speed = 6

# Enemy (Boredom Blobs) settings
enemies = []
ENEMY_RADIUS = 12
ENEMY_SPAWN_RATE = 25  # Lower = more enemies
spawn_counter = 0

# Score
score = 0

# Visual effect: List of "bursts" (ripples)
bursts = []

# Font
font = pygame.font.Font(None, 36)

# Timer / game mode settings
GAME_DURATION = 60  # seconds per round
game_state = "playing"  # "playing" or "gameover"
ORIGINAL_ENEMY_SPAWN_RATE = ENEMY_SPAWN_RATE

start_time = pygame.time.get_ticks()

def spawn_enemy():
    """Spawns an enemy at a random edge of the screen."""
    side = random.choice(['top', 'bottom', 'left', 'right'])
    if side == 'top':
        x = random.randint(0, WIDTH)
        y = -ENEMY_RADIUS
    elif side == 'bottom':
        x = random.randint(0, WIDTH)
        y = HEIGHT + ENEMY_RADIUS
    elif side == 'left':
        x = -ENEMY_RADIUS
        y = random.randint(0, HEIGHT)
    else:  # right
        x = WIDTH + ENEMY_RADIUS
        y = random.randint(0, HEIGHT)
    
    # Move diagonally towards the center (where the player usually is)
    # Slightly increase enemy speed as time passes to raise pressure
    age = (pygame.time.get_ticks() - start_time) / 1000.0
    speed_factor = 1.0 + (age / 30.0)
    dx = random.choice([-2, -1.5, 1.5, 2]) * speed_factor
    dy = random.choice([-2, -1.5, 1.5, 2]) * speed_factor
    enemies.append([x, y, dx, dy])

def create_burst(x, y):
    """Adds a satisfaction ripple effect."""
    for i in range(25):
        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(1, 5)
        dx = math.cos(angle) * speed
        dy = math.sin(angle) * speed
        # Randomize colors between gold and white
        color = (random.randint(200, 255), random.randint(180, 255), random.randint(100, 200))
        bursts.append([x, y, dx, dy, 20])  # [x, y, vx, vy, life]

# Game loop
running = True
while running:
    screen.fill(DARK_BG)
    
    # --- Event Handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if game_state == "gameover" and event.key == pygame.K_SPACE:
                # Restart the round
                score = 0
                enemies.clear()
                bursts.clear()
                ENEMY_SPAWN_RATE = ORIGINAL_ENEMY_SPAWN_RATE
                start_time = pygame.time.get_ticks()
                game_state = "playing"

    # --- Player Movement (WASD or Arrow Keys) ---
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_x += player_speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        player_y -= player_speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player_y += player_speed

    # Keep player on screen
    player_x = max(player_radius, min(WIDTH - player_radius, player_x))
    player_y = max(player_radius, min(HEIGHT - player_radius, player_y))

    # --- Timer & Spawn Enemies ---
    elapsed = (pygame.time.get_ticks() - start_time) / 1000.0
    remaining = max(0, GAME_DURATION - elapsed)

    if game_state == "playing":
        spawn_counter += 1
        if spawn_counter >= ENEMY_SPAWN_RATE:
            spawn_enemy()
            spawn_counter = 0
            # Slowly increase difficulty (more enemies spawn)
            if ENEMY_SPAWN_RATE > 8:
                ENEMY_SPAWN_RATE -= 0.02  # Tiny increment

        # Check for end of round
        if remaining <= 0:
            game_state = "gameover"

    # --- Update Enemies & Collision ---
    for enemy in enemies[:]:  # Use [:] to safely remove while iterating
        x, y, dx, dy = enemy
        # Move
        x += dx
        y += dy
        enemy[0], enemy[1] = x, y

        # Calculate distance to player
        dist = math.hypot(x - player_x, y - player_y)
        
        # COLLISION: Absorb the blob!
        if dist < player_radius + ENEMY_RADIUS:
            # Increase score
            score += 1
            # Create the satisfying golden burst at the enemy's position
            create_burst(x, y)
            # Remove the enemy
            enemies.remove(enemy)
            continue

        # Remove enemy if it goes way off screen (to save memory)
        if x < -100 or x > WIDTH + 100 or y < -100 or y > HEIGHT + 100:
            enemies.remove(enemy)

    # --- Update Bursts (Particle effects) ---
    for burst in bursts[:]:
        x, y, dx, dy, life = burst
        x += dx
        y += dy
        dx *= 0.97  # Friction to slow them down
        dy *= 0.97
        life -= 0.3
        burst[0], burst[1], burst[2], burst[3], burst[4] = x, y, dx, dy, life
        if life <= 0:
            bursts.remove(burst)

    # --- DRAW EVERYTHING ---

    # 1. Draw Bursts (Particles)
    for x, y, dx, dy, life in bursts:
        # Glow effect: size and alpha scale with life
        size = int(life * 0.6) + 2
        # Draw a soft circle (we'll just use a circle with varying radius)
        color_intensity = int(255 * (life / 20))
        # We can't do real alpha easily in basic pygame, so we'll just draw a smaller circle
        # with a bright color
        pygame.draw.circle(screen, BURST_COLOR, (int(x), int(y)), max(2, size))

    # 2. Draw Enemies (The Boredom Blobs)
    for x, y, dx, dy in enemies:
        # Outer glow (bigger, darker)
        pygame.draw.circle(screen, (80, 20, 20), (int(x), int(y)), ENEMY_RADIUS + 4)
        # Inner blob
        pygame.draw.circle(screen, ENEMY_COLOR, (int(x), int(y)), ENEMY_RADIUS)
        # Little annoyed face to make them fun (two tiny dots for eyes)
        pygame.draw.circle(screen, DARK_BG, (int(x - 4), int(y - 3)), 2)
        pygame.draw.circle(screen, DARK_BG, (int(x + 4), int(y - 3)), 2)

    # 3. Draw Player (The Speck)
    # Outer glow
    pygame.draw.circle(screen, (40, 100, 180), (int(player_x), int(player_y)), player_radius + 8)
    # Middle glow
    pygame.draw.circle(screen, (80, 150, 220), (int(player_x), int(player_y)), player_radius + 4)
    # Core player
    pygame.draw.circle(screen, PLAYER_COLOR, (int(player_x), int(player_y)), player_radius)
    # Tiny pupil to make it cute (looks like a little cell)
    pygame.draw.circle(screen, DARK_BG, (int(player_x - 5), int(player_y - 4)), 4)
    pygame.draw.circle(screen, DARK_BG, (int(player_x + 5), int(player_y - 4)), 4)

    # 4. Draw Score
    score_text = font.render(f"Boredom Absorbed: {score}", True, TEXT_COLOR)
    screen.blit(score_text, (20, 20))

    # 4b. Draw Timer
    timer_text = font.render(f"Time: {int(remaining)}", True, TEXT_COLOR)
    screen.blit(timer_text, (WIDTH - 150, 20))

    # 5. Instructions (subtle)
    inst_font = pygame.font.Font(None, 20)
    inst_text = inst_font.render("WASD to move | Absorb the red blobs", True, (100, 120, 150))
    screen.blit(inst_text, (WIDTH // 2 - 100, HEIGHT - 40))

    # Game over overlay
    if game_state == "gameover":
        overlay_font = pygame.font.Font(None, 64)
        go_text = overlay_font.render("Time's up!", True, BURST_COLOR)
        go_rect = go_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        screen.blit(go_text, go_rect)

        sub_font = pygame.font.Font(None, 28)
        sub_text = sub_font.render(f"Final Score: {score}  —  Press SPACE to restart", True, TEXT_COLOR)
        sub_rect = sub_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30))
        screen.blit(sub_text, sub_rect)

    # --- Update Display ---
    pygame.display.flip()
    clock.tick(60)  # 60 FPS

pygame.quit()