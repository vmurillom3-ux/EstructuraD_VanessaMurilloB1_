class Auto:
    # atribuos o propiedades
    # caracteristicas del auto 
    color = "Blanco"
    marca = "Hyundai"
    modelo = "Creta"
    velocidad = 300
    caballaje = 500
    asientos = 5
    
    def __init__(self, color, marca, modelo, velocidad, caballaje, asientos):
        self.color = color
        self.marca = marca
        self.modelo = modelo
        self.velocidad = velocidad
        self.caballaje = caballaje
        self.asientos = asientos
        
        # metodo, son acciones que hace o realiza el objeto
        
    def setColor(self, color):
        self.color = color
        
    def getColor(self):
        return self.color

    def setMarca(self, marca):
        self.marca = marca
    
    def getMarca(self):
        return self.marca
    
    def setModelo(self, modelo):
        self.modelo = modelo
        
    def getModelo(self):
        return self.modelo

    def setVelocidad(self, velocidad):
        self.velocidad = velocidad
        
    def getVelocidad(self):
        return self.velocidad

    def acelerar(self):
        self.velocidad += 1
        
    def frenar(self):
        self.velocidad -= 1
            
    def getInfo(self):
        info = "--- informacion del auto ---"
        info += "\n Color: " + self.getColor()
        info += "\n Marca: " + self.getMarca()
        info += "\n Modelo: " + self.getModelo()
        info += "\n Velocidad: " + str(self.getVelocidad())
        return info