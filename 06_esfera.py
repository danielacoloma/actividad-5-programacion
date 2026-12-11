from math import isfinite, pi

while True:
    try:
        radio = float(input("Radio de la esfera: ").replace(",", "."))
        if isfinite(radio) and radio >= 0:
            break
    except ValueError:
        pass
    print("Introduce un radio finito mayor o igual que cero.")

print(f"Área: {4 * pi * radio ** 2:.4f} unidades cuadradas")
print(f"Volumen: {4 * pi * radio ** 3 / 3:.4f} unidades cúbicas")
