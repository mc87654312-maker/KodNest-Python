from abc import abstractmethod, ABC
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        print("Vehicle starts")

    def stop(self):
        print("Vehicle stops") 

class BMW(Vehicle, ABC):
    def start(self):
        print("BMW starts")   

    @abstractmethod
    def stop(self):
        pass

class Mercs(BMW):
    def stop(self):
        print("Benz stop")



#v = Vehicle()
b = Mercs()
b.start()
b.stop()   
     
