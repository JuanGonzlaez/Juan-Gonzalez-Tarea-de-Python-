print()

Distancia = float(input("La distancia recorrida es: "))
Tiempo = float(input("El tiempo es: "))

if Tiempo > 0:
    
    V= Distancia/Tiempo

    print(f"la velocidad es {V}Km/h")

else:
    print("El tiempo debe ser mayor que cero")

