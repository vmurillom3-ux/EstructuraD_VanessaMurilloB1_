import clases 

persona = clases.Persona()
persona.setNombre("Patricia")
persona.setApellido("Macias")
persona.setAltura(1.55)
persona.setEdad(19)

print(f"La persona es: {persona.getNombre()} {persona.getApellido()}")
print(persona.hablar())

# parte 2: crear el informatico
informatico = clases.Informatico()
informatico.setNombre("Patricia")
informatico.setApellido("Macias")
print(f"El informatico es: {informatico.getNombre()} {informatico.getApellido()}")
print(informatico.getLenguajes())
print(informatico.caminar())