# Lista de números de 1 a 10

lista = []

for nome in range(4):
    nome = input('\nEscreva um nome: ')
    lista.append(nome)


print('\nNomes da Lista: ')
for nome in lista:
    print(nome)