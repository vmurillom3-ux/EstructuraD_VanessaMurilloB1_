# programacion orientada a objetos (POO)
# definir una clase (molde para crear mas objetos de ese tipo)
# (Auto) con caracteristicas similares

class Auto:
    # atributos o propiedades
    # caracteristicas del auto
    color = "Blanco"
    marca = "Hyundai"
    modelo = "Creta"
    velocidad = 300
    allaje = 500
    asientos = 5
    
    
    # metodos, son acciones que hace
    # o realiza el objeto (auto) (funciones)
    
    def acelerar(self):
        self.velocidad += 1
    
    def frenar(self):
        self.velocidad -= 1
        
    def getVelocidad(self):
        return self.velocidad
    
    def setColor(self, color):
        self.color = color
        
    def getColor(self):
        return self.color
    
    def setModelo(self, modelo):
        self.modelo = modelo
        
    def getModelo(self):
        return self.modelo

# crear objetos / instancias de la clase

auto = Auto()
print(auto)

print(auto.marca, auto.color)
print("Velocidad actual: ", auto.velocidad)

auto.acelerar()
auto.acelerar()
auto.acelerar()
auto.acelerar()
print("Velocidad nueva: ", auto.velocidad)

auto.frenar()
print("Velocidad nueva: ", auto.velocidad)

print("Velocidad nueva: ", auto.getVelocidad())

auto.setColor("Amarillo")
auto.setModelo("Tucson")

print(auto.marca, auto.getModelo(), auto.getColor())

# crear mas objetos de la misma clase
auto2 = Auto()
auto2.setColor("Azul")
auto2.setModelo("Elantra")

print(auto2.marca, auto2.getModelo(), auto2.getColor())

print(type(auto2))