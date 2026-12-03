
ARQUIVO = 'atletas.txt'

def carregar_dados():
    try:
        with open('ARQUIVO', 'r', encoding='utf-8') as arquivo:
            print('=====ATLETAS CADATRADOS=====')
            for indice, linha in enumerate(arquivo, 1):
                linha_limpa = linha.strip()

                if not linha_limpa:
                    continue

                altura, posicao = linha.strip().split(';')
                print(f'Atleta{indice} - Altura:{altura} - Posição:{posicao}')

    except FileNotFoundError:
        return

def cadastrar_atletas():
    print('-CADASTRAR ATLETAS-')

    with open('ARQUIVO', 'w', encoding='utf-8') as arquivo:
        altura = int(input('Digite a altura do atleta (CM):'))
        posicao = input('Digite a posição em que o atleta joga:\nLevantador\nPonteiro\nCentral\nLíbero\n')

        arquivo.write(f'{altura};{posicao}\n')

while True:
    print("===== SISTEMA DE ATLETAS DA ESCOLINHA DE VÔLEI =====\n1. Cadastrar atleta\n2. Listar atletas\n3. Consultar estatísticas\n4. Sair")

    opcao = int(input("Esolha uma opção:"))
    if opcao == 1:
        cadastrar_atletas()
    if opcao == 2:
        carregar_dados()
    #if opcao == 3:
    if opcao == 4:
        print('Encerrando programa')
        break



