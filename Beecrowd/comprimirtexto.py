def comprimir_texto(texto:str) -> str:
  resultado = ''
  caractere_atual = ''
  tamanho = 0

  for i in range(len(texto)):
    if i == 0:
      caractere_atual = texto[i]
      tamanho = 1
    else:
      char_atual = texto[i]
      if char_atual == caractere_atual:
        tamanho += 1
      else:
        resultado += caractere_atual + str(tamanho)
        caractere_atual = char_atual
        tamanho = 1
  return resultado

texto = input("Qual texto:")
comprimido = comprimir_texto(texto)
print(comprimido)