import re

texto = input("Introduce una cadena de texto: ")
# Cada grupo consecutivo de dígitos representa un entero.
numeros = [int(valor) for valor in re.findall(r"[+-]?\d+", texto)]
print("Números:", ", ".join(str(numero) for numero in numeros) or "ninguno")
print("Suma:", sum(numeros))
