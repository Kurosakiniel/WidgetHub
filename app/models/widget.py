from dataclasses import dataclass


@dataclass
class Widget:

    id: int = None
    name: str = ""
    url: str = ""
    platform: str = "Outro"
    active: bool = True

    position_x: int = 0
    position_y: int = 0

    width: int = 400
    height: int = 300