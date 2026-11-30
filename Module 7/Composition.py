class Engine:
    def __init__(self) -> None:
        pass

    def start (self):
        return "Enginee started"
class Driver:
    def __init__(self) ->None:
        pass

class Car :
    def __init__(self) -> None:
        self.engine = Engine()
        self.driver = Driver()
    
    def start (self):
        return self.engine.start()

my_car = Car()
print (my_car.start())