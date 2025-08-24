chave = {'nome'}

verificar = input('Digite a chave: ')

if verificar not in chave:
    print('Essa chave inexistente')
else:
    print('Chave existente')