while True:
    datos = input("Introduce nombre, profesión y edad separados por comas: ")
    campos = [campo.strip() for campo in datos.split(",")]
    if len(campos) == 3 and all(campos) and campos[2].isdecimal():
        print(f"Edad: {int(campos[2])} años")
        break
    print("Ejemplo: Ana, ingeniera, 30")
