frase = input('Digite uma palvra: ')
frequencia = {}

palavras = frase.split()

for palavra in palavras:
    if palavra in frequencia:
        frequencia[palavra] += 1
    else:
        frequencia[palavra] = 1

print(frequencia)