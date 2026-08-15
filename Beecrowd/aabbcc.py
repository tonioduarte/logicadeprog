def comprimir_texto(texto: str) -> str:

    if texto[0] != 'a':
        return "NÃO É POSSIVEL COMPRIMIR"

    resultado = ''
    letra_atual = ''
    tamanho = 0
    fase = 'a'

    for i in range(len(texto)):

        letra = texto[i]

        if letra != 'a' and letra != 'b' and letra != 'c':
            return "NÃO É POSSIVEL COMPRIMIR"

        if fase == 'a':

            if letra == 'a':
                pass

            elif letra == 'b':
                fase = 'b'

            else:  
                return "NÃO É POSSIVEL COMPRIMIR"

        elif fase == 'b':

            if letra == 'a':
                return "NÃO É POSSIVEL COMPRIMIR"

            elif letra == 'b':
                pass

            else:
                fase = 'c'

        elif fase == 'c':

            if letra != 'c':
                return "NÃO É POSSIVEL COMPRIMIR"

        if i == 0:
            letra_atual = texto[i]
            tamanho = 1

        else:
            if letra == letra_atual:
                tamanho += 1

            else:
                resultado += letra_atual + str(tamanho)
                letra_atual = letra
                tamanho = 1

    resultado += letra_atual + str(tamanho)

    if 'a' not in resultado:
        resultado = 'a0' + resultado
    if 'b' not in resultado:
        resultado += 'b0'
    if 'c' not in resultado:
        resultado += 'c0'

    return resultado


texto = input("Qual texto: ")
comprimido = comprimir_texto(texto)
print(comprimido)