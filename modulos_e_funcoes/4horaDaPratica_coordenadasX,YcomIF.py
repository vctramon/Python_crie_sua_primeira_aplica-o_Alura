# 4 - Solicite ao usuário as 
# coordenadas (x, y) de um ponto qualquer e utilize 
# uma estrutura if elif else para determinar em qual 
# quadrante do plano cartesiano o ponto se encontra de 
# acordo com as seguintes condições:

# Primeiro Quadrante: os valores de x e y devem ser maiores que zero;
# Segundo Quadrante: o valor de x é menor que zero e o valor de y é maior que zero;
# Terceiro Quadrante: os valores de x e y devem ser menores que zero;
# Quarto Quadrante: o valor de x é maior que zero e o valor de y é menor que zero;
# Caso contrário: o ponto está localizado no eixo ou origem.

coordenada_X = int(input('\nDigite o valor de X '))
coordenada_Y = int(input('Digite o valor de Y '))

if coordenada_X > 0 and coordenada_Y > 0:
    print('\nPrimeiro Quadrante\n')
elif coordenada_X < 0 and coordenada_Y > 0:
    print('\nSegundo Quadrante\n')
elif coordenada_X < 0 and coordenada_Y < 0:
    print('\nTerceito Quadrante\n')
elif coordenada_X > 0 and coordenada_Y < 0:
    print('\nQuarto Quadrante\n')
else:
    print('\nPonto está no eixo ou ponto de origem\n')