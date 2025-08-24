# Crie uma lista de números e utilize um loop for para calcular a soma de todos
# os elementos.Utilize um bloco try-except para lidar com possíveis exceções.

lista = [10, 5, 8, 3, 7]
soma = 0

try:
    for numero in lista:
        soma += numero
    print(f'Soma dos elementos: {soma}') 
except Exception as e:
    print(f'Ocorreu um erro: {e}')

# soma = 0
# A variável soma começa com o valor zero.

# Ela vai guardar a soma de todos os números da lista.

# try:
# O bloco try serve para tentar executar o que está dentro dele.

# Se der algum erro, o Python vai pular para o bloco except.

# for numero in lista_numeros:
#   soma += numero
# Aqui temos um laço for que percorre cada número da lista.

# Em cada repetição, ele soma o número atual com o valor da variável soma.

# Exemplo:

# 0 + 10 → soma = 10

# 10 + 5 → soma = 15

# 15 + 8 → soma = 23

# 23 + 3 → soma = 26

# 26 + 7 → soma = 33

# Print(f"Soma dos elementos: {soma}")
# Após o loop terminar, essa linha exibe o total da soma com uma f-string.

# except Exception as e:
#     print(f"Ocorreu um erro: {e}")
# Se algum erro acontecer durante o try, esse bloco será executado.

# Ele mostra a mensagem: "Ocorreu um erro: ...", com o erro real dentro de {e}.

# Soma dos elementos: 33