class Sumador:
    # metodo constructor
    def __init__(self):
        pass

    def sumar(self, a, b):
        return a+b
# Herencia: crear clases a partir de otras clases

class Calculador(Sumador):
    def restar(self, a,b):
        return a-b
    def multiplicar(self, a,b):
        return a*b
    def dividir(self, a,b):
        return a/b


calculadora = Calculador()
 # Principio: En la medida de lo posible diseño cerrado para mdoficacion abierto para extension(SOLID: 0)
 #Las clases deben definir una unica responsabilidad , todo su comportamiento esta relacionado(SOLID: 5)

a = int(input("Ingrese su número: "))
b = int(input("Ingrese otro número: "))
suma = calculadora.sumar(a, b)
resta = calculadora.restar(a, b)
multiplicar = calculadora.multiplicar(a, b)
dividir = calculadora.dividir(a, b)
print(suma, resta, multiplicar, dividir)
