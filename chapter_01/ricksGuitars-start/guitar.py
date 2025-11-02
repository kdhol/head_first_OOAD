class Guitar:
    """
    A class representing a guitar with its specifications and price.
    This class stores information about a guitar including its serial number,
    builder, model, type, woods used, and price.
    """

    def __init__(self, serial_number: str, price: float, builder: str, 
                 model: str, type_: str, back_wood: str, top_wood: str):
        """
        Initialize a new Guitar instance.

        Args:
            serial_number (str): Unique identifier for the guitar
            price (float): Price of the guitar
            builder (str): Name of the guitar manufacturer
            model (str): Model name of the guitar
            type_ (str): Type of the guitar (e.g., acoustic, electric)
            back_wood (str): Type of wood used for the guitar's back
            top_wood (str): Type of wood used for the guitar's top
        """
        self._serial_number = serial_number  # Using protected attributes with underscore
        self._price = price
        self._builder = builder
        self._model = model
        self._type = type_  # Using type_ to avoid conflict with Python's type keyword
        self._back_wood = back_wood
        self._top_wood = top_wood

    # Property getters
    @property
    def serial_number(self) -> str:
        """Get the guitar's serial number."""
        return self._serial_number

    @property
    def price(self) -> float:
        """Get the guitar's price."""
        return self._price

    @price.setter
    def price(self, new_price: float):
        """Set the guitar's price."""
        self._price = new_price

    @property
    def builder(self) -> str:
        """Get the guitar's builder/manufacturer."""
        return self._builder

    @property
    def model(self) -> str:
        """Get the guitar's model name."""
        return self._model

    @property
    def type(self) -> str:
        """Get the guitar's type."""
        return self._type

    @property
    def back_wood(self) -> str:
        """Get the type of wood used for the guitar's back."""
        return self._back_wood

    @property
    def top_wood(self) -> str:
        """Get the type of wood used for the guitar's top."""
        return self._top_wood