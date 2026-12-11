while True:
    try:
        nota = float(input("Nota entre 0 y 10: ").replace(",", "."))
        if 0 <= nota <= 10:
            break
    except ValueError:
        pass
    print("Introduce una nota válida entre 0 y 10.")

if nota < 5:
    resultado = "SUSPENSO"
elif nota < 6:
    resultado = "APROBADO"
elif nota < 7:
    resultado = "BIEN"
elif nota < 9:
    resultado = "NOTABLE"
else:
    resultado = "SOBRESALIENTE"
print(resultado)
