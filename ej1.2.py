import os 
os.system("cls")

personas = [
    {"nombre": "Mateo", "edad": 18},
    {"nombre": "Juan", "edad": 20},
    {"nombre": "Ana", "edad": 17}
]




for persona in personas:
    for k, v in persona.items():
        print(k, ":", v)