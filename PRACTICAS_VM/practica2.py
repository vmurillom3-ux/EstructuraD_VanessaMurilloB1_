"""

contador = 0
while contador < 5:
    print("Iteracion", contador)
    contador += 1

contraseña = ""
while contraseña != "vanessa":
    contraseña = input("ingrese la contraseña:")

print("acceso concedido") 

for i in range (1,11):
    print(f" {i} al cuadrado es {i**2}")
    
for i in range(20,101,20):
    print(f"{i}")
    
while True:
    opcion = input("¿Desea cpntinuar? (s/n):")
    if opcion.lower() != 's':
        break
"""
for i in range(1, 11):
    if i % 2 == 0:
        print(f"{i} es par")
    else:
        print(f"{i} es impar")
