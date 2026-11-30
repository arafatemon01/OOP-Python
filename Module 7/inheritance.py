class Furniture:
    def use (self):
        print("Furniture is used in a house")
class Chair (Furniture):
    pass

class Table (Furniture):
    pass

class Bed (Furniture):
    pass

chair = Chair()
table = Table()
bed = Bed()

chair.use()
table.use()
bed.use()