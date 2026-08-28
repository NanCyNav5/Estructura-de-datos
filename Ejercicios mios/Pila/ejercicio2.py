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

    def insertar(self, item):
            nodo=Nodo(item)
            nodo.setSiguiente(self.__tope)
            self.__tope=nodo
            self.__cantidad+=1

    def vacia(self):
            return self.__cantidad==0
    def mostrar(self):
            if not self.vacia():
                actual = self.__tope
                while actual is not None:
                    print(f"[ {actual.getDato()} ]")
                    actual = actual.getSiguiente()

def test():
    pila1=PilaEncadenada()
    pila2=PilaEncadenada()
    pila3=PilaEncadenada()
    try:
        discos1=int(input('Ingrese los valores de los discos: '))
        discos2=int(input('Ingrese los valores de los discos: '))
        discos3=int(input('Ingrese los valores de los discos: '))
        discos4=int(input('Ingrese los valores de los discos: '))
        discos5=int(input('Ingrese los valores de los discos: '))
        pila1.insertar(discos1)
        pila1.insertar(discos2)
        pila1.insertar(discos3)
        pila1.insertar(discos4)
        pila1.insertar(discos5)
        print("Pila 1:")
        pila1.mostrar()
        
    except ValueError:
        print("Debe ingresar un número entero.")
        return

test()