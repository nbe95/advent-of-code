from pathlib import Path

import pytest
from room import Room, parse_input

from common.grid import Grid

ROOMS_DIR = Path(__file__).parent / "test_rooms"


def load_room(name: str) -> Room:
    return Room.from_lines((ROOMS_DIR / f"{name}.txt").read_text().splitlines())[1]


def load_grid(name: str) -> Grid[str]:
    return Grid.from_str((ROOMS_DIR / f"{name}.txt").read_text())


@pytest.fixture
def all_rooms() -> dict[str, Room]:
    return parse_input((ROOMS_DIR / "all.txt").read_text())
