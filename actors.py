import pygame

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

        self.fire_cooldown = 0.35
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

# Create a Bullet class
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

        self.speed = 650 # pixel per secondo (usare con dt)

        base_img = pygame.image.load("./bullet.png").convert_alpha()
        scaled_img = pygame.transform.scale(base_img, (45, 95))

        self.image = scaled_img
        self.rect = self.image.get_rect(center=self.pos)

    def update(self, dt:float, screen_rect: pygame.Rect, *args, **kwargs):
        self.pos += self.dir * self.speed * dt
        self.rect.center = self.pos

        if not self.rect.colliderect(screen_rect):
            self.kill()