def leer_numero(mensaje):
    while True:
        try:
            return float(input(mensaje).replace(",", "."))
        except ValueError:
            print("Introduce un número válido.")


while True:
    print("\n1. Sumar\n2. Restar\n3. Multiplicar\n4. Dividir\n5. Salir")
    opcion = input("Elige una opción: ").strip().lower()
    if opcion in ("5", "salir"):
        break
    if opcion not in ("1", "2", "3", "4"):
        print("Opción desconocida.")
        continue
    a = leer_numero("Primer número: ")
    b = leer_numero("Segundo número: ")
    if opcion == "1":
        resultado = a + b
    elif opcion == "2":
        resultado = a - b
    elif opcion == "3":
        resultado = a * b
    elif b == 0:
        print("No se puede dividir entre cero.")
        continue
    else:
        resultado = a / b
    print(f"Resultado: {resultado:g}")
