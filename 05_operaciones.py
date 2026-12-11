a = float(input("Primer número: ").replace(",", "."))
b = float(input("Segundo número: ").replace(",", "."))
print(f"Multiplicación: {a * b:g}")
print(f"Suma: {a + b:g}")
print(f"Resta: {a - b:g}")
if b == 0:
    print("División: no se puede dividir entre cero.")
else:
    print(f"División: {a / b:g}")
