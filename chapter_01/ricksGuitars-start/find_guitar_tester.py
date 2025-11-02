from inventory import Inventory
from guitar import Guitar


def initialize_inventory(inventory: Inventory) -> None:
    """
    Initialize the inventory with a pre-defined list of guitars.

    Args:
        inventory (Inventory): The inventory to initialize
    """
    # Add acoustic guitars
    inventory.add_guitar(
        "11277", 3999.95, "Collings", "CJ", "acoustic", "Indian Rosewood", "Sitka"
    )
    inventory.add_guitar(
        "122784", 5495.95, "Martin", "D-18", "acoustic", "Mahogany", "Adirondack"
    )
    inventory.add_guitar(
        "76531",
        6295.95,
        "Martin",
        "OM-28",
        "acoustic",
        "Brazilian Rosewood",
        "Adriondack",
    )
    inventory.add_guitar(
        "77023",
        6275.95,
        "Martin",
        "D-28",
        "acoustic",
        "Brazilian Rosewood",
        "Adirondack",
    )
    inventory.add_guitar(
        "1092", 12995.95, "Olson", "SJ", "acoustic", "Indian Rosewood", "Cedar"
    )
    inventory.add_guitar(
        "566-62", 8999.95, "Ryan", "Cathedral", "acoustic", "Cocobolo", "Cedar"
    )

    # Add electric guitars
    inventory.add_guitar(
        "V95693", 1499.95, "Fender", "Stratocastor", "electric", "Alder", "Alder"
    )
    inventory.add_guitar(
        "V9512", 1549.95, "Fender", "Stratocastor", "electric", "Alder", "Alder"
    )
    inventory.add_guitar(
        "70108276", 2295.95, "Gibson", "Les Paul", "electric", "Mahogany", "Maple"
    )
    inventory.add_guitar(
        "82765501",
        1890.95,
        "Gibson",
        "SG '61 Reissue",
        "electric",
        "Mahogany",
        "Mahogany",
    )
    inventory.add_guitar(
        "6 29584",
        2100.95,
        "PRS",
        "Dave Navarro Signature",
        "electric",
        "Mahogany",
        "Maple",
    )


def main():
    """
    Main function to test the guitar search functionality.
    Creates an inventory, initializes it with guitars, and searches for a specific guitar.
    """
    # Set up Rick's guitar inventory
    inventory = Inventory()
    initialize_inventory(inventory)

    # Create a guitar with Erin's preferences
    what_erin_likes = Guitar(
        "", 0, "fender", "Stratocastor", "electric", "Alder", "Alder"
    )

    # Search for a matching guitar
    guitar = inventory.search(what_erin_likes)

    # Print results
    if guitar:
        print(f"""Erin, you might like this {guitar.builder} {guitar.model} {guitar.type} guitar:
   {guitar.back_wood} back and sides,
   {guitar.top_wood} top.
You can have it for only ${guitar.price}!""")
    else:
        print("Sorry, Erin, we have nothing for you.")


if __name__ == "__main__":
    main()
