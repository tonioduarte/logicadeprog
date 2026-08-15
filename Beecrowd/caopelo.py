def caopelo(N, M, Buracos):

    buracos = [] # lista que guarda os buracos

    for i in range(N + 1):
        buracos.append(0)

    for i in range(M):
        posicao = Buracos[i] # marca as tábuas quebradas usando o indice de Buracos (Buracos != buracos)
        buracos[posicao] = 1

    formas = [] # guarda as formas de chegar em cada tábua

    for i in range(N + 1):
        formas.append(0)

    formas[0] = 1 # o começo sempre existe

    for i in range(1, N + 1): # percorrendo a ponte

        if buracos[i] == 1: # se for buraco não pode parar
            formas[i] = 0

        else:

            if i >= 1:
                formas[i] = formas[i] + formas[i - 1] # pulo de uma tábua

            if i >= 2:
                formas[i] = formas[i] + formas[i - 2] # pulo de 2 tábuas

            formas[i] = formas[i] % 1000000007

    return formas[N]

N = int(input("tamanho da ponte: "))
M = int(input("quantas tábuas caíram: "))

Buracos = []

for i in range(M):
    posicao = int(input("posição do buraco: "))
    Buracos.append(posicao)

print(caopelo(N, M, Buracos))