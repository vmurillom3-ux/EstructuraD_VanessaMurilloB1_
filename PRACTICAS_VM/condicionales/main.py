anio_limite = 2016
anio_equipo = int(input("ingrese el año del equipo:"))

if anio_equipo <= anio_limite:
    print(f"Equipo {anio_equipo}: es del {anio_limite} o antes -> ANTIGUO ")
else:
    print(f"Equipo {anio_equipo}: posterior a {anio_limite} -> VIGENTE).")


print("ejemplo 2")
nombre = "vanessa murillo"
ciudad = "Guayaquil"
continente = "Europa"
edad = 15
mayoria_de_edad = 18

if edad >= mayoria_de_edad:
    print(f"{nombre} es mayor de edad!!")
    
    if continente != "America":
        print("el usuario NO es americano")
    else:
        print(f"Es americano y de {ciudad}")    

else:
    print(f"{nombre} NO es mayor de edad")
    
print("EJEMPLO 3")

dia = int(input("Introduce el numero del dia de la semana:  "))

if dia == 1:
    print("Es lunes")
else:
    if dia == 2:
        print("Es martes")
    else:
        if dia == 2:
            print("Es martes")
        else:
            if dia == 3:
                print("Es miercoles")
            else:
                if dia == 4:
                    print("Es jueves")
                else:
                    if dia == 5:
                        print("Es viernes")
                    else:
                        print("Es fin de semana")

dia = int(input("Introduce el numero del dia de la semana:  "))

if dia == 1:
    print("Es lunes")
elif dia == 2:
    print("Es martes")
elif dia == 3:
    print("Es miercoles")
elif dia == 4:
    print("Es jueves")
elif dia == 5:
    print("Es viernes")
else:
    print("Es fin de semana")