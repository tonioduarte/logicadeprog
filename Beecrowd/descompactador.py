def descomprimir_texto(texto: str) -> str:

    resultado = ''
    i = 0

    while i < len(texto):

        letra = texto[i]
        i += 1

        numero = ''

        while i < len(texto) and '0' <= texto[i] <= '9':
            numero += texto[i]
            i += 1

        resultado += letra * int(numero)

    return resultado


texto = input("Texto comprimido: ")
print(descomprimir_texto(texto))