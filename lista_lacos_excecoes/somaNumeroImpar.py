# 3 - Utilize um loop for para calcular a soma dos números ímpares de 1 a 10.
soma = 0

for i in range(1,11,2):
    soma +=i 
print(soma)

# for i in range(1, 11, 2):
# Esse for vai percorrer os números de 1 até 10, pulando de 2 em 2.

# range(1, 11, 2) significa:

# Comece no 1

# Vá até 11 (mas não inclui o 11)

# Vá de 2 em 2 (isso faz pegar só os números ímpares)