from typing import List, Optional
from builder import Builder
from type import Type
from wood import Wood
from guitar import Guitar


class Inventory:
    """
    Manages a collection of Guitar objects.
    Allows adding guitars, retrieving by serial number, and searching for matches.
    """

    def __init__(self):
        self.guitars: List[Guitar] = []

    def add_guitar(
        self,
        serial_number: str,
        price: float,
        builder: Builder,
        model: str,
        type_: Type,
        back_wood: Wood,
        top_wood: Wood,
    ) -> None:
        guitar = Guitar(
            serial_number, price, builder, model, type_, back_wood, top_wood
        )
        self.guitars.append(guitar)

    def get_guitar(self, serial_number: str) -> Optional[Guitar]:
        for guitar in self.guitars:
            if guitar.serial_number == serial_number:
                return guitar
        return None

    def search(self, search_guitar: Guitar) -> List[Guitar]:
        matching_guitars: List[Guitar] = []
        for guitar in self.guitars:
            # Ignore serial number and price
            if search_guitar.builder != guitar.builder:
                continue
            model = search_guitar.model.lower()
            if model and model != guitar.model.lower():
                continue
            if search_guitar.type != guitar.type:
                continue
            if search_guitar.back_wood != guitar.back_wood:
                continue
            if search_guitar.top_wood != guitar.top_wood:
                continue
            matching_guitars.append(guitar)
        return matching_guitars
