# 5 - Solicite ao usuário um número e, em seguida, utilize um loop for para imprimir a tabuada desse número, indo de 1 a 10.

numero = int(input('Digite um número: '))

print(f'\nTabuada do {numero}:\n')

for i in range(1,11):
    resultado = numero * i
    print(f'{numero} X {i}: {resultado} ')

# print(f'{numero} x {i} = {resultado}')
# Essa linha está dentro do for, então ela é executada várias vezes, uma para cada valor de i (de 1 a 10), e o print() pula de linha automaticamente a cada vez.

# Se você quiser imprimir tudo na mesma linha, dá pra fazer isso também, usando o end='':

# print(f'{numero} X {i}: {resultado} ', end=' ')