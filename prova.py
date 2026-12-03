ARQUIVO = 'atletas.txt'


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def carregar_dados():
    try:
        with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
            print('===== ATLETAS CADASTRADOS =====')
            contador = 0
            for num_linha, linha in enumerate(arquivo, 1):
                linha_limpa = linha.strip()
                if not linha_limpa:
                    continue

                partes = linha_limpa.split(';')
                if len(partes) != 2:
                    print(f"Linha {num_linha} ignorada por formato inválido: {linha_limpa}")
                    continue

                altura_str, posicao = partes[0].strip(), partes[1].strip()
                try:
                    altura_val = int(altura_str)
                except ValueError:
                    print(f"Linha {num_linha} ignorada por altura inválida: {linha_limpa}")
                    continue

                contador += 1
                print(f'Atleta {contador} - Altura: {altura_val} cm - Posição: {posicao}')

            if contador == 0:
                print('Nenhum atleta válido encontrado no arquivo.')
    except FileNotFoundError:
        print('Nenhum arquivo de atletas encontrado ainda.')


def cadastrar_atletas():
    print('- CADASTRAR ATLETAS -')
    altura = ler_inteiro('Digite a altura do atleta (cm): ')
    posicao = input(
        'Digite a posição em que o atleta joga:\nLevantador\nPonteiro\nCentral\nLíbero\n'
    ).strip()

    try:
        with open(ARQUIVO, 'a', encoding='utf-8') as arquivo:
            arquivo.write(f'{altura};{posicao}\n')
        print('Atleta cadastrado com sucesso!')
    except OSError as erro:
        print(f'Erro ao salvar os dados no arquivo: {erro}')


def consultar_estatisticas():
    print("===== ESTATÍSTICAS =====")
    total_atletas = 0
    total_levantador = 0
    total_ponteiro = 0
    total_central = 0
    total_libero = 0

    mais_alto = None
    posicao_mais_alto = ""
    mais_baixo = None
    posicao_mais_baixo = ""

    try:
        with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
            for num_linha, linha in enumerate(arquivo, 1):
                linha_limpa = linha.strip()
                if not linha_limpa:
                    continue

                partes = linha_limpa.split(';')
                if len(partes) != 2:
                    print(f"Linha {num_linha} ignorada por formato inválido: {linha_limpa}")
                    continue

                altura_str, posicao_raw = partes[0].strip(), partes[1].strip()
                try:
                    altura_avaliar = int(altura_str)
                except ValueError:
                    print(f"Linha {num_linha} ignorada por altura inválida: {linha_limpa}")
                    continue

                posicao_normalizada = posicao_raw.lower()
                total_atletas += 1

                if posicao_normalizada == "levantador":
                    total_levantador += 1
                elif posicao_normalizada == "ponteiro":
                    total_ponteiro += 1
                elif posicao_normalizada == "central":
                    total_central += 1
                elif posicao_normalizada in ("líbero", "libero"):
                    total_libero += 1

                if mais_alto is None or altura_avaliar > mais_alto:
                    mais_alto = altura_avaliar
                    posicao_mais_alto = posicao_raw

                if mais_baixo is None or altura_avaliar < mais_baixo:
                    mais_baixo = altura_avaliar
                    posicao_mais_baixo = posicao_raw

        if total_atletas == 0:
            print("Nenhum atleta cadastrado.")
        else:
            print(f"Total de atletas: {total_atletas}")
            print(f"Levantadores: {total_levantador}")
            print(f"Ponteiros: {total_ponteiro}")
            print(f"Centrais: {total_central}")
            print(f"Líberos: {total_libero}")
            print(f"Atleta mais alto: {mais_alto} cm ({posicao_mais_alto})")
            print(f"Atleta mais baixo: {mais_baixo} cm ({posicao_mais_baixo})")
    except FileNotFoundError:
        print("Nenhum arquivo de atletas encontrado ainda.")


while True:
    print(
        "\n===== SISTEMA DE ATLETAS DA ESCOLINHA DE VÔLEI =====\n"
        "1. Cadastrar atleta\n"
        "2. Listar atletas\n"
        "3. Consultar estatísticas\n"
        "4. Sair"
    )

    opcao = ler_inteiro("Escolha uma opção: ")

    if opcao == 1:
        cadastrar_atletas()
    elif opcao == 2:
        carregar_dados()
    elif opcao == 3:
        consultar_estatisticas()
    elif opcao == 4:
        print('Encerrando programa')
        break
    else:
        print('Opção inválida.')