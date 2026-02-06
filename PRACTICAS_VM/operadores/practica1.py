temperatura = 32
if temperatura > 30:
    print("hace calor")

usuario_activo = True
if usuario_activo:
    print("Bienvenido al sistema")
    
stock = 10
if stock > 0:
    print("producto disponible")
else:
    print("producto agotado")

contraseña = "admin123"
entrada = input("ingrese la cotraseña: ")
if entrada == contraseña:
    print("acceso concedido")
else:
    print("acceso denegado")
x = 5
y = 10

print (x == y)
print (x != y)
print (x < y)
print (x >= 3)       