nombre = input("Introduce tu nombre: ").strip()
letras = sum(caracter.isalpha() for caracter in nombre)
print(f"{nombre.upper()} tiene {letras} letras")
