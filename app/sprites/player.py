import math
from os import path
from typing import TYPE_CHECKING

from pygame import MOUSEBUTTONDOWN, Event, K_a, K_d, K_s, K_w, Surface
from pygame.image import load as load_image
from pygame.key import ScancodeWrapper
from pygame.key import get_pressed as get_keys_pressed
from pygame.mouse import get_pos
from pygame.sprite import Group, Sprite
from pygame.transform import rotate, scale

from app.game.config import Config
from app.sprites.bullet import Bullet

if TYPE_CHECKING:
    from pygame.rect import Rect


class Player(Sprite):
    _config: Config
    _speed: int
    _angle: int | float
    _width: int = 52
    _height: int = 43
    _x: int | float
    _y: int | float
    _image_original: Surface
    _bullets_group: Group[Bullet]

    def __init__(
        self,
        config: Config,
        x: int | float,
        y: int | float,
        bullets_group: Group,
    ) -> None:
        super().__init__()

        self._config: Config = config

        self._x: int | float = x
        self._y: int | float = y

        self._bullets_group: Group[Bullet] = bullets_group

        loaded_image: Surface = load_image(
            path.join(self._config.ASSETS_DIR, "player", "player_gun.png")
        ).convert_alpha()

        self._image_original: Surface = scale(loaded_image, (self._width, self._height))

        self.rect: Rect = self._image_original.get_rect(
            center=(self._x + self._width / 2, self._y + self._height / 2)
        )

        self._speed = 200
        self._angle = 0

    @property
    def x(self) -> int | float:
        return self._x

    @property
    def y(self) -> int | float:
        return self._y

    def _input_handler(self, dt: float) -> None:
        keys: ScancodeWrapper = get_keys_pressed()
        mx, my = get_pos()

        if keys[K_w]:
            self._y -= self._speed * dt

        if keys[K_s]:
            self._y += self._speed * dt

        if keys[K_a]:
            self._x -= self._speed * dt

        if keys[K_d]:
            self._x += self._speed * dt

        self._rotation_handler(mx, my)

    def _check_bounds(self) -> None:
        if self._x < 0:
            self._x = 0

        if self._x + self._width > self._config.WIDTH:
            self._x = self._config.WIDTH - self._width

        if self._y < 0:
            self._y = 0

        if self._y + self._height > self._config.HEIGHT:
            self._y = self._config.HEIGHT - self._height

    def _rotation_handler(self, mx: int, my: int) -> None:
        angle_rad: int | float = math.atan2(
            my - (self._y + self._height / 2), mx - (self._x + self._width / 2)
        )
        angle_cel: int | float = math.degrees(angle_rad)

        self._angle: int | float = angle_cel

        rotated: Surface = rotate(self._image_original, -self._angle)
        self.image: Surface = rotated
        self.rect: Rect = rotated.get_rect(
            center=(self._x + self._width / 2, self._y + self._height / 2)
        )

    def _shoot(self) -> None:
        rad = math.radians(self._angle)
        offset = 30

        barrel_x = self._x + self._width / 2 + math.cos(rad) * offset
        barrel_y = self._y + self._height / 2 + math.sin(rad) * offset

        bullet = Bullet(self._config, barrel_x, barrel_y, self._angle)

        self._bullets_group.add(bullet)

    def handle_event(self, event: Event) -> None:
        if event.type == MOUSEBUTTONDOWN and event.button == 1:
            self._shoot()

    def update(self, dt: float) -> None:
        self._input_handler(dt)
        self._check_bounds()
