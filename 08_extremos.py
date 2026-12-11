numeros = []
while len(numeros) < 5:
    try:
        numero = float(input(f"Número {len(numeros) + 1} de 5: ").replace(",", "."))
        numeros.append(numero)
    except ValueError:
        print("Introduce un número válido.")

print(f"Máximo: {max(numeros):g}")
print(f"Mínimo: {min(numeros):g}")
