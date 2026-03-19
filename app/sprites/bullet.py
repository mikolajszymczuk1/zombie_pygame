import math
from typing import TYPE_CHECKING

from pygame import SRCALPHA, Surface
from pygame.draw import circle
from pygame.sprite import Sprite
from pygame.transform import rotate

from app.game.config import Config

if TYPE_CHECKING:
    from pygame.rect import Rect


class Bullet(Sprite):
    _config: Config
    _speed: int
    _angle: int | float
    _radius: int = 10
    _x: int | float
    _y: int | float
    _vx: int | float
    _vy: int | float
    _image_original: Surface

    def __init__(
        self, config: Config, x: int | float, y: int | float, angle: int | float
    ) -> None:
        super().__init__()

        self._config: Config = config

        self._x: int | float = x
        self._y: int | float = y

        self._speed = 300

        self._angle: int | float = angle
        rad: int | float = math.radians(self._angle)
        self._vx: int | float = math.cos(rad) * self._speed
        self._vy: int | float = math.sin(rad) * self._speed

        self._image_original = Surface((self._radius, self._radius), SRCALPHA)

        circle(
            self._image_original,
            self._config.BLACK,
            (self._radius // 2, self._radius // 2),
            self._radius // 2,
        )

        self.rect: Rect = self._image_original.get_rect(
            center=(self._x + self._radius / 2, self._y + self._radius / 2)
        )

        self.image: Surface = self._image_original

    def update(self, dt: float) -> None:
        self._x += self._vx * dt
        self._y += self._vy * dt

        rotated: Surface = rotate(self._image_original, -self._angle)

        self.rect: Rect = rotated.get_rect(
            center=(self._x + self._radius / 2, self._y + self._radius / 2)
        )
