




personas = [
    {"nombre": "Mateo", "edad": 18},
    {"nombre": "Juan", "edad": 20},
    {"nombre": "Ana", "edad": 17}
]

print("Primer diccionario:", personas[0])
print("Nombre de la primera persona:", personas[0]["nombre"])
print("Edad de la segunda persona:", personas[1]["edad"])


for persona in personas:
    for k, v in persona.items():
        print(k, ":", v)