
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

    def suprimir(self):
            if self.vacia():
                raise Exception("Pila vacia")
            else:
                elemento = self.__tope.getDato()
                self.__tope = self.__tope.getSiguiente()
                self.__cantidad -= 1
                return elemento
    
    def factorial(self):
        if self.__cantidad==0:
            return 1
        else:
            elemento= self.suprimir()
            res= elemento * self.factorial()
            return res

    def mostrar(self):
            if not self.vacia():
                actual = self.__tope
                while actual is not None:
                    print(f"[ {actual.getDato()} ]")
                    actual = actual.getSiguiente()
    

def test():
    p=PilaEncadenada()
    try:
        p.insertar(1)
        p.insertar(2)
        p.insertar(3)
        p.insertar(4)
        p.insertar(5)
        
        print("El factorial es:", p.factorial())
    except Exception as e:
        print(e)

test()