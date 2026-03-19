import math
from os import path
from random import randint
from typing import TYPE_CHECKING

from pygame import Surface
from pygame.image import load as load_image
from pygame.sprite import Sprite
from pygame.transform import rotate, scale

from app.game.config import Config

if TYPE_CHECKING:
    from pygame.rect import Rect


class Zombie(Sprite):
    _config: Config
    _speed: int
    _angle: int | float
    _width: int = 35
    _height: int = 43
    _x: int | float
    _y: int | float
    _image_original: Surface

    def __init__(
        self,
        config: Config,
        x: int | float,
        y: int | float,
    ) -> None:
        super().__init__()

        self._config: Config = config

        self._x: int | float = x
        self._y: int | float = y

        loaded_image: Surface = load_image(
            path.join(self._config.ASSETS_DIR, "zombie", "zombie.png")
        ).convert_alpha()

        self._image_original: Surface = scale(loaded_image, (self._width, self._height))
        self.image: Surface = self._image_original

        self.rect: Rect = self._image_original.get_rect(
            center=(self._x + self._width / 2, self._y + self._height / 2)
        )

        self._speed = randint(100, 150)
        self._angle = 0

    def _check_bounds(self) -> None:
        if self._x < 0:
            self._x = 0

        if self._x + self._width > self._config.WIDTH:
            self._x = self._config.WIDTH - self._width

        if self._y < 0:
            self._y = 0

        if self._y + self._height > self._config.HEIGHT:
            self._y = self._config.HEIGHT - self._height

    def _move(self, dt: float, mx: int | float, my: int | float) -> None:
        angle_rad: int | float = math.atan2(
            my - (self._y + self._height / 2), mx - (self._x + self._width / 2)
        )
        angle_cel: int | float = math.degrees(angle_rad)

        self._angle: int | float = angle_cel

        rotated: Surface = rotate(self._image_original, -self._angle)
        self.image: Surface = rotated

        self._vx: int | float = math.cos(angle_rad) * self._speed
        self._vy: int | float = math.sin(angle_rad) * self._speed

        self._x += self._vx * dt
        self._y += self._vy * dt

        self.rect: Rect = rotated.get_rect(
            center=(self._x + self._width / 2, self._y + self._height / 2)
        )

    def update(self, dt: float, player_x: int | float, player_y: int | float) -> None:
        self._move(dt, player_x, player_y)
        self._check_bounds()
