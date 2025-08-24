# Lista de números de 1 a 10

lista = []

for _ in range(10):
    numero = int(input('\nDigite um número: '))
    lista.append(numero)

print('\nNúmeros selecionados')
for numero in lista:
    print(numero)
