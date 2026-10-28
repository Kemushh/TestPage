## Ejercicio 2
## IMSS Votar
## 26.10.26

print("¿La persona es mayor de edad (En México, la mayoria de edad es a partir de los 18 años de edad)?")
edad = int(input("Escribe tu edad:\n")) ## es ToString().
if edad >= 18:
    print("Eres mayor de edad: Puedes tramitar tu creedencial para votar.")
else:
    print(f"Eres menor de edad: Usted no puede votar. Le faltan: {18 - edad} años de edad-")