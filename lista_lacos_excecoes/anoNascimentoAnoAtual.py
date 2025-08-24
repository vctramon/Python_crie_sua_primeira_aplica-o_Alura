# Lista com o ano que você nasceu e o ano atual.

lista = []

for _ in range(2):
    ano = int(input('\nDigite seu Ano de nascimento e o Ano atual '))
    lista.append(ano)

print('\nAno de nascimento e Ano atual')
print(*lista, sep=', ')