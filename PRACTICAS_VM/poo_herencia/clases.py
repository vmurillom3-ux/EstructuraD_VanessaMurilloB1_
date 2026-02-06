# HERENCIA: Es la posibilidad de compartir atributos
# y metodos entre clases. Diferentes clases hereden
# de otras

class Persona:
    
    def getNombre(self):
        return self.nombre
        
    def getApellido(self):
        return self.apellido
    
    def getEdad(self):
        return self.edad
        
    def getAltura(self):
        return self.altura
    
    def setNombre(self, nombre):
        self.nombre = nombre
        
    def setApellido(self, apellido):
        self.apellido = apellido
        
    def setEdad(self, edad):
        self.edad = edad
        
    def setAltura(self, altura):
        self.altura = altura
        
    def caminar(self):
        return "Estoy caminando"
    
    def dormir(self):
        return "Estoy durmiendo"
    
    def hablar(self):
        return "Estoy hablando"
    
    
class Informatico(Persona):
    
    def __init__(self):
        self.lenguajes = "HTML, CSS, JavaScript"
        self.experiencia = 5
    
    def getLenguajes(self):
        return self.lenguajes
    
    def aprender(self, lenguajes):
        self.lenguajes = lenguajes
        return self.lenfuajes
    
    def programar(self):
        return "Estoy programando"
    
    def repararPC(self):
        return "He reparado tu PC"
        