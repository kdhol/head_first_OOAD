from builder import Builder
from type import Type
from wood import Wood
from typing import Union


class Guitar:
    """
    Represents a guitar with its specifications and price.
    Uses enums for builder, type, and woods.
    """

    def __init__(
        self,
        serial_number: str,
        price: float,
        builder: Builder,
        model: str,
        type_: Type,
        back_wood: Wood,
        top_wood: Wood,
    ):
        self.serial_number = serial_number
        self.price = price
        self.builder = builder
        self.model = model
        self.type = type_
        self.back_wood = back_wood
        self.top_wood = top_wood

    def __str__(self):
        return (
            f"Guitar(serial_number={self.serial_number}, price={self.price}, "
            f"builder={self.builder}, model={self.model}, type={self.type}, "
            f"back_wood={self.back_wood}, top_wood={self.top_wood})"
        )
