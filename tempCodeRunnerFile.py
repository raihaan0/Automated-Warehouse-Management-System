def load_inventory(filename=r"C:\Users\raiha\Downloads\python assignment\inventory.txt"):
    """Load inventory from a text file into the inventory dictionary."""
    with open(filename) as f:
        for line in f:
            (item_name, quantity) = line.strip() and line.split(",")
            inventory[(item_name)] = quantity
        return inventory
    pass
