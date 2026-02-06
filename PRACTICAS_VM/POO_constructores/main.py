from auto import Auto

carro = Auto("Celeste", "Renault", "Sandero", 350, 200, 5)
print(carro.getColor())
print(carro.getModelo())

print(carro.getInfo())

carro1 = Auto("verde", "chevrolet", "camaro", 400, 250, 2)
print(carro1.getInfo())

# detectar tipado de objetos, comparar con el nombre especifico 
# de la clase

if type(carro1) == Auto:
    print("Es un objeto correcto")
else:
    print("No es un objeto")