from random import randint

from pygame import QUIT, Vector2, init
from pygame.display import flip, set_caption, set_mode
from pygame.event import get as get_events
from pygame.sprite import Group, groupcollide, spritecollide
from pygame.surface import Surface
from pygame.time import Clock

from app.game.config import Config
from app.sprites.player import Player
from app.sprites.zombie import Zombie


class Game:
    _config: Config
    _screen: Surface
    _clock: Clock
    _running: bool

    _player_group: Group

    def __init__(self, config: Config) -> None:
        init()

        self._config: Config = config

        self._screen: Surface = set_mode((self._config.WIDTH, self._config.HEIGHT))
        set_caption(self._config.TITLE)

        self._clock: Clock = Clock()
        self._running: bool = True

        self._player_group: Group = Group()
        self._bullets_group: Group = Group()
        self._zombies_group: Group = Group()

        self._time_since_last_zombie_spawn: float = 0
        self._zombie_spawn_interval: float = randint(1, 3) * 0.3

    def _before_run(self) -> None:
        self._create_player()
        self._create_zombie()

    def _create_player(self) -> None:
        self._player = Player(
            self._config,
            self._config.WIDTH // 2 - 40 / 2,
            self._config.HEIGHT // 2 - 40 / 2,
            self._bullets_group,
        )

        self._player_group.add(self._player)

    def _create_zombie(self) -> None:
        top_left_corner = Vector2(50, 50)
        top_right_corner = Vector2(self._config.WIDTH - 50, 50)
        bottom_left_corner = Vector2(50, self._config.HEIGHT - 50)
        bottom_right_corner = Vector2(self._config.WIDTH - 50, self._config.HEIGHT - 50)

        all_corners: list[Vector2] = [
            top_left_corner,
            top_right_corner,
            bottom_left_corner,
            bottom_right_corner,
        ]

        random_corner: Vector2 = all_corners[randint(0, len(all_corners) - 1)]

        zombie = Zombie(
            self._config,
            random_corner.x,
            random_corner.y,
        )

        self._zombies_group.add(zombie)

    def _events(self) -> None:
        """
        Game events
        """

        for event in get_events():
            if event.type == QUIT:
                self._running = False

            self._player.handle_event(event)

    def _update(self, dt: float) -> None:
        """
        Any game logic
        """

        self._player_group.update(dt)
        self._zombies_group.update(dt, self._player.x, self._player.y)
        self._bullets_group.update(dt)

        # Check for bullet-zombie collisions
        groupcollide(
            self._bullets_group,
            self._zombies_group,
            True,
            True,
        )

        # Check for zombie-player collisions
        if spritecollide(self._player, self._zombies_group, False):
            self._running = False

        # Spawn zombies at intervals
        self._time_since_last_zombie_spawn += dt
        if self._time_since_last_zombie_spawn >= self._zombie_spawn_interval:
            self._create_zombie()
            self._time_since_last_zombie_spawn = 0
            self._zombie_spawn_interval = randint(1, 3) * 0.3

    def _draw(self) -> None:
        """
        Draw everything on the screen
        """

        self._screen.fill(self._config.CREAM)

        self._player_group.draw(self._screen)
        self._zombies_group.draw(self._screen)
        self._bullets_group.draw(self._screen)

        flip()

    def run(self) -> None:
        """
        Main game loop
        """

        self._before_run()

        while self._running:
            dt: float = self._clock.tick(self._config.FPS) / 1000

            self._events()

            self._update(dt)

            self._draw()
