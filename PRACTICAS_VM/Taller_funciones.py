#Caso B: “Asistente de tiempo” (minutos ↔ horas y comparación)
#Contexto: Convertir minutos a horas/minutos y comparar dos duraciones.
#Funciones sugeridas:
#1. Ejecuta código: mostrar_bienvenida() → imprime qué conversiones soporta.
#2. Retorna valor: convertir_a_horas(minutos) → retorna texto con horas y minutos (ej.
#130 → 2h 10m).
#3. Recibe valores: mostrar_conversion(minutos, resultado) → imprime “X minutos =
#...”.
#4. Recibe + retorna: comparar_duraciones(min1, min2) → retorna cuál es mayor o si
#son iguales.
#Salida esperada: conversiones y mensaje de comparación (mayor/igual/menor).

def mostrar_bienvenida():                                                  
    print("Bienvenido al Asistente de Tiempo ⏱️")
    print("Funciones soportadas:")
    print("- Convertir minutos a horas y minutos.")
    print("- Mostrar conversiones.")
    print("- Comparar dos duraciones.")
    print("\n")

def convertir(minutos):     # esta funcion es la que retorna el minutos convertido a horas
    horas = minutos // 60
    mins = minutos % 60
    return f"{horas}h {mins}m"

def conversion(minutos, resultado):  # esta es la funcion  que recibe lo retornado de la conversion
    print(f"{minutos} minutos = {resultado}")

def comparaciones(min1, min2):     # esta funcion es la que recibe y retorna el mensaje de comparacion dado de las conversiones anteriores
    if min1 > min2:
        return f"{min1} minutos es mayor que {min2} minutos"
    elif min1 < min2:
        return f"{min1} minutos es menor que {min2} minutos"
    else:
        return f"{min1} minutos es igual a {min2} minutos"


mostrar_bienvenida()

min1 = int(input("Ingresar primer minutos: "))
min2 = int(input("Ingresar segundo minutos: "))

res1 = convertir(min1)  
res2 = convertir(min2)   


conversion(min1, res1)
conversion(min2, res2)


mensaje = comparaciones(min1, min2)
print(mensaje)


#todas las funciones se ejcutan paso a paso
#La funcion definida en la funcion convertir(minutos) es la que retorna el minutos convertido a horas
#colocando convertir() y luego poner el minuto que se desas a convertir
#res1 = convertir(90)  
#res2 = convertir(210)
#La funcion definida en la funcion conversion(minutos, resultado) es la que recibe lo retornado de la conversion
#conversion(90, res1)
#conversion(210, res2)
#La funcion definida en la funcion comparaciones(min1, min2) es la que recibe y retorna el mensaje de comparacion dado de las conversiones anteriores
#mensaje = comparaciones(90, 210)
#print(mensaje)
#1 funcion que ejecuta codigo y no recibe, ni retorna
#2 funcion que recibe parametros y retorna valor
#3 funcion que recibe valores pero no retorna
#4 funcion que recibe párametros y regresa un valor 