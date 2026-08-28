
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

    def factorial(self,n):
        if n==0:
            return 1
        else:
            res= n * self.factorial(n-1)
            return res

def test():
    p=PilaEncadenada()
    try:
        print("Factorial de 5:", p.factorial(5))
    except Exception as e:
        print(e)

test()