#Tabla “por campos” (listas por atributo)
#Ejemplo 1
# Ejemplo (campo → lista)
usuarios = [[], []]     # [nombres,ids]
usuarios[0].append('Ana')
usuarios[1].append('010203')
usuarios[0].append('Patricia')
usuarios[1].append('026206')
# imprimir 1er registro
print(usuarios[0][0],
usuarios[1][0])
print(usuarios[0][1],
usuarios[1][1])

#Tabla “por registros” (filas = entidades)
#Ejemplo 2
# Ejemplo (registro → fila)
personas = []
personas.append(['Ana', '010203'])
personas.append(['Luis', '040506'])
# imprimir 2do registro
print(personas[1][0],
personas[1][1])

#Acceder y actualizar: tabla[fila][columna]
#Ejemplo 3
# Acceso + actualización
mi_tabla = [['Juan', 'Laura'], [21, 32]]
print(mi_tabla[0][1]) #Juan
print(mi_tabla[1][0]) #32
mi_tabla[0][0] = 22    # actualizar

#Acceder y actualizar: tabla[fila][columna]
#Ejemplo 4
mi_tabla = [['Juan', 'Laura'], [21, 32]]
#Muestra Juan (la primera posicion es la 0, 0)
print(mi_tabla[0][0])
#Muestra 32 (última fila, segunda columna)
print(mi_tabla[-1][1])
#Muestra 21
print(mi_tabla[1][0])
#Muestra Laura
print(mi_tabla[0][1])
#Muestra la lista con nombres
print(mi_tabla[0])

#Recorrer una tabla
#Ejemplo 5.
#Opción A: por elementos
for fila in mi_tabla:
    for celda in fila:
        print(celda)

#Opción B: por índices
for i in range(len(mi_tabla)):
    for j in range(len(mi_tabla[i])):
        print(mi_tabla[i][j])
