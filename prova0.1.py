ARQUIVO = 'atletas.txt'


def carregar_dados():
    try:
        with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
            print('===== ATLETAS CADASTRADOS =====')
            contador = 0
            for linha in arquivo:
                linha_limpa = linha.strip()
                if not linha_limpa:
                    continue

                partes = linha_limpa.split(';')
                if len(partes) != 2:
                    continue

                altura, posicao = partes[0].strip(), partes[1].strip()
                contador += 1
                print(f'Atleta {contador} - Altura: {altura} cm - Posição: {posicao}')
    except FileNotFoundError:
        print('Nenhum arquivo de atletas encontrado ainda.')


def cadastrar_atletas():
    print('- CADASTRAR ATLETAS -')
    while True:
        try:
            altura = int(input('Digite a altura do atleta (cm): '))
            break
        except ValueError:
            print('Digite um número inteiro válido para a altura.')

    posicao = input(
        'Digite a posição em que o atleta joga:\nLevantador\nPonteiro\nCentral\nLíbero\n'
    ).strip()

    with open(ARQUIVO, 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'{altura};{posicao}\n')
    print('Atleta cadastrado com sucesso!')


while True:
    print(
        "\n===== SISTEMA DE ATLETAS DA ESCOLINHA DE VÔLEI =====\n"
        "1. Cadastrar atleta\n"
        "2. Listar atletas\n"
        "3. Consultar estatísticas\n"
        "4. Sair"
    )

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Digite uma opção numérica válida.")
        continue

    if opcao == 1:
        cadastrar_atletas()
    elif opcao == 2:
        carregar_dados()
    elif opcao == 3:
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
                for linha in arquivo:
                    linha_limpa = linha.strip()
                    if not linha_limpa:
                        continue

                    partes = linha_limpa.split(';')
                    if len(partes) != 2:
                        continue

                    altura_str, posicao_raw = partes[0].strip(), partes[1].strip()
                    altura_avaliar = int(altura_str)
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
    elif opcao == 4:
        print('Encerrando programa')
        break
    else:
        print('Opção inválida.')