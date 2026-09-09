from abc import ABC, abstractmethod 
class personaje(ABC):
    @abstractmethod
    def atacar(self):
        pass

class Guerrero(personaje):
    def atacar(self):
        return "El guerrero ataca con espada."
class Mago(personaje):
    def atacar(self):
        return "El mago lanza fuego."          


for personaje in [Guerrero(), Mago()]:
    print(personaje.atacar())