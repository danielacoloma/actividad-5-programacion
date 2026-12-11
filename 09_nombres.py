nombres = []
while True:
    nombre = input("Nombre (fin para terminar): ").strip()
    if nombre.casefold() == "fin":
        break
    if nombre:
        nombres.append(nombre)

if nombres:
    print("Nombres introducidos:")
    for nombre in nombres:
        print(nombre)
else:
    print("No se han introducido nombres.")
