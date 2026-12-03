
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
    with open('ARQUIVO', 'a', encoding='utf-8') as arquivo:
        altura = int(input('Digite a altura do atleta (CM):'))
        posicao = input('Digite a posição em que o atleta joga:\nLevantador\nPonteiro\nCentral\nLíbero\n')
        arquivo.write(f'{altura};{posicao}\n')

while True:
    print("===== SISTEMA DE ATLETAS DA ESCOLINHA DE VÔLEI =====\n1. Cadastrar atleta\n2. Listar atletas\n3. Consultar estatísticas\n4. Sair")

    opcao = int(input("Esolha uma opção:"))
    total_atletas = 0
    total_levantador = 0
    total_ponteiro = 0
    total_central = 0
    total_libero = 0
    if opcao == 1:
        cadastrar_atletas()
    if opcao == 2:
        carregar_dados()
    if opcao == 3:
        print("===== ESTATÍSTICAS =====")
        mais_alto = 0
        posicao_mais_alto = ""
        mais_baixo = None
        posicao_mais_baixo = ""

        with open('ARQUIVO', 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                linha_limpa = linha.strip()

                if not linha_limpa:
                    continue
                total_atletas += 1
                if posicao == "Levantador":
                    total_levantador += 1
                elif posicao == "Ponteiro":
                    total_ponteiro += 1
                elif posicao == "Central":
                    total_central += 1
                elif posicao == "Libero":
                    total_libero += 1
                altura, posicao = linha.strip().split(';')
                altura_avaliar = int(altura)
                posicao = posicao.strip()

                if altura_avaliar > mais_alto:
                    mais_alto = altura_avaliar
                    posicao_mais_alto = posicao
                if mais_baixo is None or altura_avaliar < mais_baixo:
                    mais_baixo = altura_avaliar
                    posicao_mais_baixo = posicao


        print(f"Total de atletas: {total_atletas}")
        print(f"Levantador: {total_levantador}")
        print(f"Atleta mais alto:\n {mais_alto}")
        print(f'Posição mais alto:\n {posicao_mais_alto}')

        print(f"Atleta mais baixo:\n {mais_baixo}")
        print(f"Posição mais baixo:\n {posicao_mais_baixo}")
        print()
    if opcao == 4:
        print('Encerrando programa')
        break



