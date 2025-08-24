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

match (coordenada_X, coordenada_Y):
    case (x,y) if x > 0 and y > 0:
        print('\nPrimeiro Quadrante\n')
    case (x,y) if x < 0 and y > 0:
        print('\nSegundo Quadrante\n')
    case (x,y) if x < 0 and y < 0:
        print('\nTerceiro Quadrante\n')
    case (x,y) if x > 0 and y < 0:
        print('\nQuadrante Quadrante\n')    
    case _:
        print('\nPonto está localizado no eixo ou origem\n')
