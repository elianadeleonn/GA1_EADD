# EADD
# Ejercicio 8
import pyfiglet
from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

print("🤓Ejercicio 8")

nombres = []
edades = []
while True:
    nombre = input("👀Ingrese el nombre del alumno: ")
    if nombre == "*":
        break
    nombres.append(nombre)
    edad = int(input("👀Ingrese la edad del alumno: "))
    if nombre != "*":
        edades.append(edad)

edad_max = max(edades)
print("🤓Alumnos mayores de edad: ")
for nombre, eadad in zip(nombres, edades):
    if edad >= 18:
        print(nombre)

        print("🤓Alumnos mayores")
        for nombre, edad in zip(nombres, edades):
            if edad == edad_max:
                print(nombre)