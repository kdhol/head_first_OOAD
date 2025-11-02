from enum import Enum


class Type(Enum):
    ACOUSTIC = "acoustic"
    ELECTRIC = "electric"
    UNSPECIFIED = "unspecified"

    def __str__(self):
        return self.value
