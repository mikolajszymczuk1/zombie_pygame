from pathlib import Path


class Config:
    TITLE: str = "Zombie Game"

    BASE_DIR: Path = Path(__file__).parent.parent
    ASSETS_DIR: Path = BASE_DIR / "assets"

    WIDTH: int = 1000
    HEIGHT: int = 800

    FPS: int = 60

    BLACK = (0, 0, 0)
    CREAM = (255, 195, 112)
    BROWN = (51, 34, 13)
    RED = (179, 0, 0)
    GREEN = (0, 219, 77)
