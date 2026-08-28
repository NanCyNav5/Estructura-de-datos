
class Nodo:
    __dato:int
    __siguiente:object

    def __init__(self, dato) -> None:
        self.__dato=dato
        self.__siguiente=None

    def getDato(self):
        return self.__dato
    
    def setSiguiente(self, sig):
        self.__siguiente=sig
        
    def getSiguiente(self):
        return self.__siguiente

class PilaEncadenada:
    __tope:Nodo
    __cantidad:int

    def __init__(self) -> None:
        self.__tope=None
        self.__cantidad=0

    def vacia(self):
        return self.__cantidad==0

    def insertar(self, item):
        nodo=Nodo(item)
        nodo.setSiguiente(self.__tope)
        self.__tope=nodo
        self.__cantidad+=1

    def mostrar(self):
        if not self.vacia():
            actual = self.__tope
            while actual is not None:
                print(f"[ {actual.getDato()} ]")
                actual = actual.getSiguiente()

    def suprimir(self):
        if self.vacia():
            raise Exception("Pila vacia")
        else:
            elemento = self.__tope.getDato()
            self.__tope = self.__tope.getSiguiente()
            self.__cantidad -= 1
            return elemento

def test():
    p=PilaEncadenada()
    try:
        p.insertar(10)
        p.insertar(30)
        p.insertar(50)
        p.insertar(13)
        p.mostrar()
        print("Elemento suprimido:", p.suprimir())
        p.mostrar()
    except Exception as e:
        print(e)


test()
    