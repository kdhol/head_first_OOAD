from builder import Builder
from type import Type
from wood import Wood
from inventory import Inventory
from guitar import Guitar


def initialize_inventory(inventory: Inventory) -> None:
    inventory.add_guitar(
        "11277",
        3999.95,
        Builder.COLLINGS,
        "CJ",
        Type.ACOUSTIC,
        Wood.INDIAN_ROSEWOOD,
        Wood.SITKA,
    )
    inventory.add_guitar(
        "V95693",
        1499.95,
        Builder.FENDER,
        "Stratocastor",
        Type.ELECTRIC,
        Wood.ALDER,
        Wood.ALDER,
    )
    inventory.add_guitar(
        "V9512",
        1549.95,
        Builder.FENDER,
        "Stratocastor",
        Type.ELECTRIC,
        Wood.ALDER,
        Wood.ALDER,
    )
    inventory.add_guitar(
        "122784",
        5495.95,
        Builder.MARTIN,
        "D-18",
        Type.ACOUSTIC,
        Wood.MAHOGANY,
        Wood.ADIRONDACK,
    )
    inventory.add_guitar(
        "76531",
        6295.95,
        Builder.MARTIN,
        "OM-28",
        Type.ACOUSTIC,
        Wood.BRAZILIAN_ROSEWOOD,
        Wood.ADIRONDACK,
    )
    inventory.add_guitar(
        "70108276",
        2295.95,
        Builder.GIBSON,
        "Les Paul",
        Type.ELECTRIC,
        Wood.MAHOGANY,
        Wood.MAHOGANY,
    )
    inventory.add_guitar(
        "82765501",
        1890.95,
        Builder.GIBSON,
        "SG '61 Reissue",
        Type.ELECTRIC,
        Wood.MAHOGANY,
        Wood.MAHOGANY,
    )
    inventory.add_guitar(
        "77023",
        6275.95,
        Builder.MARTIN,
        "D-28",
        Type.ACOUSTIC,
        Wood.BRAZILIAN_ROSEWOOD,
        Wood.ADIRONDACK,
    )
    inventory.add_guitar(
        "1092",
        12995.95,
        Builder.OLSON,
        "SJ",
        Type.ACOUSTIC,
        Wood.INDIAN_ROSEWOOD,
        Wood.CEDAR,
    )
    inventory.add_guitar(
        "566-62",
        8999.95,
        Builder.RYAN,
        "Cathedral",
        Type.ACOUSTIC,
        Wood.COCOBOLO,
        Wood.CEDAR,
    )
    inventory.add_guitar(
        "6 29584",
        2100.95,
        Builder.PRS,
        "Dave Navarro Signature",
        Type.ELECTRIC,
        Wood.MAHOGANY,
        Wood.MAPLE,
    )


def main():
    inventory = Inventory()
    initialize_inventory(inventory)

    what_erin_likes = Guitar(
        "", 0, Builder.FENDER, "Stratocastor", Type.ELECTRIC, Wood.ALDER, Wood.ALDER
    )
    matching_guitars = inventory.search(what_erin_likes)  # Should return a list

    if matching_guitars:
        print("Erin, you might like these guitars:")
        for guitar in matching_guitars:
            print(
                f"  We have a {guitar.builder} {guitar.model} {guitar.type} guitar:\n     {guitar.back_wood} back and sides,\n     {guitar.top_wood} top.\n  You can have it for only ${guitar.price}!\n  ----"
            )
    else:
        print("Sorry, Erin, we have nothing for you.")


if __name__ == "__main__":
    main()
