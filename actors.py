import pygame
import math

original_img = pygame.image.load("./ship.png").convert_alpha()

class Player(pygame.sprite.Sprite):

    def __init__(self, x: float, y: float,  *groups):
        super().__init__(*groups)
        # player vars that's gonna update everytime
        self.pos = pygame.Vector2(
            (x,y)
        ) # center of the screen point type in a tuple
        self.dir = pygame.Vector2(
            0,0
        ) # no tuple because it's stores direction

        self.speed = 500 # pixels for second
        self.width = 180
        self.height = 180
        self.radius = 90

        self.original_image = original_img
        self.original_image = pygame.transform.scale(self.original_image, (self.width, self.height))

        self.image = self.original_image
        
        self.rect = self.image.get_rect(center=self.pos) # reference

        self.fire_cooldown = 0.25
        self.fire_timer = 0.0

    def update(self, dt: float, keys: pygame.key.ScancodeWrapper, screen_rect: pygame.Rect, *args, **kwargs):
    # reset the direction
        self.dir.x, self.dir.y = 0, 0

        if keys[pygame.K_LEFT]:
            self.dir.x =  -1
        if keys[pygame.K_RIGHT]:
            self.dir.x = 1
        if keys[pygame.K_UP]:
            self.dir.y = -1
        if keys[pygame.K_DOWN]:
            self.dir.y = 1

        if self.dir.magnitude_squared() > 0: 
            self.dir = self.dir.normalize() # unitless

        self.pos += self.speed * self.dir * dt

        self.rect.center = (
            self.pos.x,
            self.pos.y
        ) # change position of center of rect

        # doesn't allow to go outside of boundary rect passed
        self.rect.clamp_ip(
            screen_rect
        )

        self.pos.update(
            self.rect.center
        )

        self.fire_timer -= dt
        return super().update(*args, **kwargs)

    def shoot (self, bullet_group: pygame.sprite.Group):
        up = pygame.Vector2(0, -1)
        spawn_x = self.rect.centerx
        spawn_y = self.rect.top -10 # poco sopra punta superiore
        Bullet(spawn_x, spawn_y, up, bullet_group)

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float, direction: pygame.Vector2, *groups):
        super ().__init__(*groups)

        self.pos = pygame.Vector2(x, y)

        # Se arriva un vettore (0, 0), usiamo (0, -1) verso l'alto come direzione di riserva                       
        self.dir = pygame.Vector2(direction)
        if self.dir.length_squared() == 0:
            self.dir = pygame.Vector2(0, -1)
        else:
            self.dir = self.dir.normalize()

        self.speed = 800 # pixel per secondo (usare con dt)

        base_img = pygame.image.load("./bullet.png").convert_alpha()
        scaled_img = pygame.transform.scale(base_img, (45, 95))

        self.image = scaled_img
        self.rect = self.image.get_rect(center=self.pos)

    def update(self, dt:float, screen_rect: pygame.Rect, *args, **kwargs):
        self.pos += self.dir * self.speed * dt
        self.rect.center = self.pos

        if screen_rect is not None and not self.rect.colliderect(screen_rect):
            self.kill()

class Enemy(pygame.sprite.Sprite):
    def __init__(
        self,
        x: float,
        y: float,
        image: pygame.Surface,
        *groups,
        speed: float = 140.0,
        hp: int = 1,
        points: int = 10,
        entry_dir: int = 0,
        wave_amp: float = 90.0,
        wave_freq: float = 3.0,
        target_x: float | None = None,
        target_y: float | None = None,
        drift_speed: float = 6.0,
        entry_duration: float = 1.6,
        loop_radius: float = 24.0,
    ):
        super().__init__(*groups)
        self.base_image = image
        self.image = image
        self.pos = pygame.Vector2(x, y)
        self.start_pos = pygame.Vector2(x, y)
        self.rect = self.image.get_rect(center=self.pos)
        self.speed = speed
        self.hp = hp
        self.points = points
        self.age = 0.0
        self.entry_time = 0.0
        self.entry_duration = entry_duration
        self.entry_dir = entry_dir
        self.wave_amp = wave_amp
        self.wave_freq = wave_freq
        self.loop_radius = loop_radius
        self.drift_speed = drift_speed
        self.arrived = False
        self.target = pygame.Vector2(float(target_x), float(target_y)) if isinstance (target_x, (int,float)) and isinstance(target_y, (int, float)) else None

    def update(self, dt: float, screen_rect: pygame.Rect | None = None, *args, **kwargs):
        self.age += dt

        if self.target is not None and not self.arrived:
            self.entry_time += dt
            t = min(1.0, self.entry_time / max(0.001, self.entry_duration))

            base_pos = self.start_pos.lerp(self.target, t)
            angle = t * 2.0 * math.pi
            envelope = math.sin(t * math.pi)
            loop_r = min(self.loop_radius, 50.0)
            circle_x = math.cos(angle) * loop_r * self.entry_dir * envelope 
            circle_y = -abs(math.sin(angle)) * loop_r * envelope

            self.pos = base_pos + pygame.Vector2(circle_x, circle_y)
            self.image = self.base_image
            self.rect = self.image.get_rect(center=(round(self.pos.x), round(self.pos.y)))
                     
            if t >= 1.0 :
                self.pos = self.target.copy()
                self.image = self.base_image
                self.rect = self.image.get_rect(center=(round(self.pos.x), round(self.pos.y)))
                self.arrived = True

        else:
            self.pos.y += self.drift_speed * dt
            self.rect.center = (round(self.pos.x), round(self.pos.y))

        if screen_rect is not None and self.rect.top > screen_rect.bottom:
            self.kill()