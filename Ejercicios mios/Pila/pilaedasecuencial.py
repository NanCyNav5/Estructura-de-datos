import numpy as np
class pila:
    __tope:int #cuantos elementos tengo actualmente
    __dimension:int #de cuanto va ser mi arreglo
    __puntos:np.ndarray #arreglo donde guardo mis elementos 

    def __init__(self,dimension):
       self.__puntos = np.empty(dimension, dtype=object)
       self.__tope = -1
       self.__dimension = dimension

    def insertar(self,unpunto):
        if self.__tope< self.__dimension-1:
            self.__tope += 1
            self.__puntos[self.__tope]=unpunto
            
        else:
            raise Exception("La pila está llena")


    def mostrar(self):
        if self.vacia():
            return
        for i in range(self.__tope, -1, -1):
            print(self.__puntos[i])

    def suprimir(self):
        if self.vacia():
            raise Exception("La pila está vacía")

        x = self.__puntos[self.__tope]
        self.__tope -= 1
        return x

    def vacia(self):
        return self.__tope == -1
    def test(self):
        try:
            self.insertar(8)
            self.insertar(9)
            self.insertar(40)
            self.insertar(7)
            self.insertar(15)
            self.mostrar()
            x = self.suprimir()
            print("Se eliminó:", x)
            self.mostrar()
        except Exception as e:
            print(e)

if __name__ == "__main__":
    p = pila(5)
    p.test()