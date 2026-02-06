"""
def nombreDeMiFuncion(parametros):
    #BLOQUE / CONJUNTO DE INSTRUCCIONES
    
nombreDeMiFuncion(mi_parametro)    
   
"""

#Ejemplo 1
 
def muestraNombre():
    print("vanessa")
    print("Dayanna")
    print("Angela")
    print("\n")
    
muestraNombre()
muestraNombre()
muestraNombre()

#Ejemplo 2
def mostrarTuNombre(nombre):
    print(f"Tu nombre es: {nombre}")
    
mostrarTuNombre("Vanessa")
mostrarTuNombre("Dayanna")
mostrarTuNombre("Annie")

#variante, ingreso por consola, un parametro

def mostrarTuNombre(nombre):
    print(f"Tu nombre es: {nombre} ")

nombre = input("Introduce tu nomnbre:")
mostrarTuNombre(nombre)   

#variante, ingreso por consola, dos parametro
def mostrarTuNombre(nombre,edad):
    print(f"Tu nombre es: {nombre} ")
    if edad >= 18:
        print("Y es mayor de edad")

nombre = input("Introduce tu nomnbre:")
edad = int(input("Introduce tu edad:"))
mostrarTuNombre(nombre, edad)   

#Ejemplo: Tabla de multiplicar
#implementando funciones

def tabla(numero):
    print(f"tabla de multiplicar del numero: {numero}")
    
    for contador in range(1,11):
        operacion = numero*contador
        print(f"{numero} x {contador} = {operacion}")
    print("\n")    
    
tabla(7)
tabla(5)
tabla(9)

print("------------")
for numero_tabla in range(1,11):
    tabla(numero_tabla)
    
#return o devolver datos
"La sentencia return en Python se utiliza dentro de funciones para finalizar su ejecución y devolver un valor específico al código que la llamó. Permite enviar resultados, objetos o datos calculados, siendo fundamental para reutilizar la lógica. Si no se usa returno no tiene valor, la función devuelve None"

def saludame(nombre):
    saludo = f"Hola, saludame {nombre}"
    return saludo

print(saludame("Vanessa Murillo"))

#Ejemplo 2 return

def sumar(a,b):
    return a + b #retorna el resultado de la suma

total = sumar(80,120)
print(total)

def funcion_vacia():
    return #Sala de la funcion

print(funcion_vacia())

print("\n*** CALCULADORA ***")
def calculadora(numero1, numero2, basicas = False):
    suma = numero1 + numero2
    resta = numero1 - numero2
    multiplicacion = numero1 * numero2
    division = numero1 / numero2
    
    cadena = ""
    
    if basicas!= False:
        cadena+= "Suma: " + str(suma)
        cadena+= "\n"
        cadena+= "Resta: " + str(resta)
        cadena+= "\n"
    else:
        cadena+= "Multiplicacion:" + str(multiplicacion)
        cadena+= "\n"
        cadena+= "Division:" + str(division)
        cadena+= "\n"
    return cadena
print(calculadora(10,5,False))    