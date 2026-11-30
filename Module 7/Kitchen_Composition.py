#define a class for a stove
class Stove :
    def __init__(self, num_burners):
        self.num_burners = num_burners
        self.on = False
    def turn_on (self):
        self.on = True
        print ("Stove is now on.")

#Define a class for a sink
class Sink:
    def __init__(self, num_faucets):
        self.num_faucets = num_faucets
        self.water_on = False

    def turn_water_on (self):
        self.water_on = True
        print ("water is now on")

    def turn_water_off (self):
        self.water_on = False
        print("water is now off")

#define a class for a fridge
class Fridge:
    def __init__(self,num_shelves, capacity):
        self.num_shelves = num_shelves
        self.capacity = capacity
        self.contents = []

    def add_food (self, food):
        self.contents.append (food)
        print (f"Added {food} to the fridge ")

    def remove_food (self, food):
        self.contents.remove (food)
        print(f"removed {food} from the fridge.")


class Countertop:
    def __init__(self, length, width):
        self.length = length
        self.width = width
        self.items = []

    def add_item (self, item):
        self.items.append (item)
        print (f"Added {item} to the countertop")

    def remove_item (self, item):
        self.items.remove (item)
        print (f"Remove {item} from the countertop")


class Kitchen:
    def __init__ (self, stove, sink, fridge, countertop):
        self.stove = stove
        self.sink = sink
        self.fridge = fridge
        self.countertop = countertop

stove = Stove (4)
sink = Sink (2)
fridge = Fridge (3, 200)
countertop = Countertop (10, 5)

kitchen = Kitchen (stove, sink , fridge,countertop)

kitchen.stove.turn_on ()
kitchen.fridge.add_food ("Milk")
kitchen.countertop.add_item ("mixing bowl")