# 3 - Solicite um nome de usuário e uma senha e use uma estrutura if else para verificar se o nome de usuário e a senha fornecidos correspondem 
# aos valores esperados determinados por você.


usuario_correto = 'fulano'
senha_correta =  123

usuario = input('Digite o usuario ')
senha = int(input('Digite a senha '))

if usuario != usuario_correto or senha != senha_correta:
    print('Usuário ou senha incorretos')
else:
    print('Login efetuado')