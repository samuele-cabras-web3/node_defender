from preprocess import pygame, screen, screen_rect, clock
from actors import Player, Bullet, Enemy
import random

# Global variables
running = True
fps = 60 # frames for second
dt = 0 # frames speed

player = Player(screen.get_width() / 2, screen.get_height() / 2)

bullets = pygame.sprite.Group()

enemies = pygame.sprite.Group()

score = 0
enemy_img = pygame.transform.scale(
    pygame.image.load("./enemy1.png").convert_alpha(), (60, 60)
)

cols = max(1, int((screen_rect.width - 60) // 62))
rows = 5
grid_width = (cols - 1) * 62
margin_x = (screen_rect.width - grid_width) / 2
spacing_x = 62
spacing_y = 56

wave_queue = []
print("W,H:", screen_rect.width, screen_rect.height, "cols:", cols, "rows:", rows, "margin_x:", margin_x)
for i in range(cols *rows):
    r = i // cols
    c = i % cols
    entry_dir = -1 if (r % 2 == 0) else 1
    stagger_x = 14 if (r % 2 == 1) else -14
    jitter_y = (c % 2) * 8
    hp = 1 if r < 2 else 1
    wave_queue.append({
        "entry_dir": entry_dir,
        "target_x": margin_x + c * spacing_x,
        "target_y": 55 + r * spacing_y,
        "hp": hp,
        "speed": 460.0,
        "points": hp * 10,
    })

    spawn_timer = 0.0
    spawn_interval = 0.06


NUM_STARS = 80
stars = [
    {
        "x": random.randint(0, screen_rect.width),
        "y": random.randint(0, screen_rect.height),
        "speed": random.uniform(60, 220),
        "size": random.choice([1, 2, 2])
    }
    for _ in range(NUM_STARS)
]

while running:
    # Let's Listen Global Window Events
    for event in pygame.event.get():
        # window x is clicked
        if event.type == pygame.QUIT:
            running = False
        
    dt = clock.tick(fps) / 1000
    
    # Normal keyboard click events 
    keys = pygame.key.get_pressed()

    if player.fire_timer <= 0:
        player.shoot(bullets)
        player.fire_timer = player.fire_cooldown

    if keys[pygame.K_ESCAPE]:
        running = False
        
    screen.fill((0, 0, 0))

    for star in stars:
        star["y"] += star["speed"] * dt
        if star["y"] > screen.get_height():
            star["y"] = 0
            star["x"] = random.randint(0, screen.get_width())

        pygame.draw.circle(
            screen,
            (220, 220, 235),
            (int(star["x"]), int(star["y"])),
            star["size"],
        )

    if wave_queue:
        
        spawn_timer -= dt
        if spawn_timer <= 0:
            cfg = wave_queue.pop(0)
            start_x = -40 if cfg["entry_dir"] == -1 else screen_rect.width + 40
            start_y = 55
            max_y = screen_rect.height * 0.45
            safe_target_y = min(float(cfg["target_y"]), max_y)
            Enemy(
                start_x,
                start_y,
                enemy_img,
                enemies,
                speed=cfg["speed"],
                hp=cfg["hp"],
                points=cfg["points"],
                entry_dir=cfg["entry_dir"],
                target_x=cfg["target_x"],
                target_y=safe_target_y,
                drift_speed=16.0,
                loop_radius=24.0,
            )
            spawn_timer = spawn_interval

    
    
    enemies.update(dt, screen_rect)

    trigger_radius = 55.0
    player.pos = pygame.Vector2(player.rect.center)
    game_over = False

    for enemy in list(enemies):
        if not enemy.arrived:
            continue

        if enemy.pos.distance_to(player.pos) <= trigger_radius:
            enemy.kill()
            game_over = True
            break

        if enemy.rect.bottom >= player.rect.top:
            game_over = True
            break

    if game_over:
        player.kill()
        state = "game_over"
        running = False

    hits = pygame.sprite.groupcollide(enemies, bullets, False, True)
    for enemy, hit_bullets in hits.items():
        enemy.hp -= len(hit_bullets)
        if enemy.hp <= 0:
            score += enemy.points
            enemy.kill()
    
    bullets.update(dt, screen_rect)
    player.update(dt, keys, screen_rect)

    # draw the player_surface on sreen like sticky notes
    screen.blit(
        player.image, player.rect
    )


    #Game code end

    bullets.draw(screen)
    enemies.draw(screen)

    pygame.display.flip()
    

pygame.quit()