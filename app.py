nombre=input("Ingrese su nombre: ")
edad=int(input("Ingrese su edad: "))
print(type(edad))

def saludar(nombre, edad):
    print(f"Hola {nombre}, tienes {edad} años.")
    
saludar(nombre, edad)

def sumar(a, b):
    return a + b

resultado=sumar(5, 3)

if resultado > 5:
    print("La suma es mayor que 5.")
else:
    print("La suma es menor o igual a 5.")

