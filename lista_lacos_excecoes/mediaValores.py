# Construa um código que calcule a média dos valores em uma lista. 
# Utilize um bloco try-except para lidar com a divisão por zero, caso a lista esteja vazia.

lista = [1,2,3,4]

try:
    soma = sum(lista)
    quantidade = len(lista)
    media = soma / quantidade
    print(f'A média é: {media}')
except ZeroDivisionError:
    print('Não é possível calcular com a lista vazia')

# soma = sum(lista_numeros)
# A função sum()soma todos os valores da lista.

# Exemplo:10 + 20 + 30 + 40 + 50 = 150

# quantidade = len(lista_numeros)
# A função len()conta quantos elementos existem na lista.

# Nenhum exemplo acima:len([10, 20, 30, 40, 50]) = 5

# Se a lista estiver vazia:len([]) = 0