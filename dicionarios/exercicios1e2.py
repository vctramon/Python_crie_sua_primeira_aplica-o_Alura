import os

pessoa = [{'nome': 'Raimundo',
           'idade': '30',
           'cidade' : 'Piaui',
           'profissao': ''
         }]

def finalizar():
    exibir_subtitulos('Finalizando')

def exibir_subtitulos(texto):
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def exibir_opcao():
    print('1 - Modificar Cidade')
    print('2 - Adicionar profissão')
    print('3 - Remover item')
    print('4 - Exibir dados da pessoa')
    print('5 - Finalizar App')

def finalizar():
    exibir_subtitulos('Finalizando App')

def voltar_menu():
    input('\nDigite qualquer tecla: ')
    main()

def exibir_pessoa():
    exibir_subtitulos('Pessoa listada')

    print(f'{'Nome'.ljust(10)} | {'Idade'.ljust(10)} | {'Cidade'.ljust(10)} | {'Profissão'.ljust(10)}')
    for dados in pessoa:
        nome = dados['nome']
        idade = dados['idade']
        cidade = dados['cidade']
        profissao = dados['profissao']
        print(f'{nome.ljust(10)} | {idade.ljust(10)} | {cidade.ljust(10)} | {profissao.ljust(10)}' )

    voltar_menu()
    


def modificar():
    exibir_subtitulos('Modificando Cidade')

    nova_cidade = input('Coloque o nome da Cidade que deseja atualizar: ')

    for cidade in pessoa:
        cidade['cidade'] = nova_cidade

    print(f'Cidade atualizada para {nova_cidade}')

    voltar_menu()


def adicionar():
    exibir_subtitulos('Adicionando Profissão')

    adicionar_profissao = input('Digite a Profissão que deseja adicionar: ')
    pessoa[0]['profissao'] = adicionar_profissao

    print(f'Profissão {adicionar_profissao} adicionada.')
    voltar_menu()


def remover():
    exibir_subtitulos('Removendo Item')
    print('Qual item deseja remover ?')
    print('1- Nome')
    print('2- Idade')
    print('3- Cidade')
    print('4- Profissão')

    try:
        opcao = int(input('Escolha um número para remover: '))
        if opcao == 1:
            pessoa[0]['nome'] = ''
            print('Nome removido com sucesso')
        elif opcao == 2: 
            pessoa[0]['idade'] = ''
            print('Idade removido com sucesso')
        elif opcao == 3:
            pessoa[0]['cidade'] = ''
            print('Cidade removido com sucesso')
        elif opcao == 4:
            pessoa[0]['profissao']
            print('Profissão removido com sucesso')
    except:
        print('Opção inválida')

    voltar_menu()


def escolha_opcao():
    try:
        opcao_escolhida = int(input('\nEscolha uma opção: '))
        if opcao_escolhida == 1:
            modificar()
        elif opcao_escolhida == 2:
            adicionar()
        elif opcao_escolhida == 3:
            remover()
        elif opcao_escolhida == 4:
             exibir_pessoa()
        elif opcao_escolhida == 5:
            finalizar()
    except:
        exibir_opcao()

def main():
    os.system('cls')
    exibir_opcao()
    escolha_opcao()

if __name__ == '__main__':
    main()