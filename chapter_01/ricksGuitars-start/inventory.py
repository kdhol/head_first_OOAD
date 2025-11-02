from typing import List, Optional
from guitar import Guitar


class Inventory:
    """
    A class to manage a collection of guitars.
    Provides functionality to add guitars, search for specific guitars,
    and retrieve guitars by serial number.
    """

    def __init__(self):
        """Initialize an empty inventory of guitars."""
        self._guitars: List[Guitar] = []

    def add_guitar(
        self,
        serial_number: str,
        price: float,
        builder: str,
        model: str,
        type_: str,
        back_wood: str,
        top_wood: str,
    ) -> None:
        """
        Add a new guitar to the inventory.

        Args:
            serial_number (str): Unique identifier for the guitar
            price (float): Price of the guitar
            builder (str): Name of the guitar manufacturer
            model (str): Model name of the guitar
            type_ (str): Type of the guitar (e.g., acoustic, electric)
            back_wood (str): Type of wood used for the guitar's back
            top_wood (str): Type of wood used for the guitar's top
        """
        guitar = Guitar(
            serial_number, price, builder, model, type_, back_wood, top_wood
        )
        self._guitars.append(guitar)

    def get_guitar(self, serial_number: str) -> Optional[Guitar]:
        """
        Find a guitar by its serial number.

        Args:
            serial_number (str): The serial number to search for

        Returns:
            Optional[Guitar]: The matching Guitar object if found, None otherwise
        """
        # Using Python's list comprehension and next() for more idiomatic code
        return next(
            (
                guitar
                for guitar in self._guitars
                if guitar.serial_number == serial_number
            ),
            None,
        )

    def search(self, search_guitar: Guitar) -> Optional[Guitar]:
        """
        Search for a guitar in inventory that matches the specified criteria.

        Args:
            search_guitar (Guitar): A Guitar object containing the search criteria

        Returns:
            Optional[Guitar]: The first matching Guitar object if found, None otherwise
        """
        for guitar in self._guitars:
            # Ignore serial number since that's unique
            # Ignore price since that's unique

            # Check builder
            if search_guitar.builder and search_guitar.builder != guitar.builder:
                continue

            # Check model
            if search_guitar.model and search_guitar.model != guitar.model:
                continue

            # Check type
            if search_guitar.type and search_guitar.type != guitar.type:
                continue

            # Check back wood
            if search_guitar.back_wood and search_guitar.back_wood != guitar.back_wood:
                continue

            # Check top wood
            if search_guitar.top_wood and search_guitar.top_wood != guitar.top_wood:
                continue

            # All criteria match
            return guitar

        # No match found
        return None
