raizPasta = "C:\\Users\\João Pedro Sousa\\Desktop\\Python\\Mundo3\\Exercícios\\ex115\\logConsultas\\nomes.txt"


def validarArquivo(nome):
    try:
        a = open(nome, "rt")
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True


def linhaDiv(tam=42):
    print("-" * tam)


def cabecalho():
    txt = "MENU"
    print(txt.center(40))


def opcoesMenu():
    listaOpcoes = [
        "Cadastrar Pessoas",
        "Mostrar Pessoas Cadastradas",
        "Sair",
        "Limpar Log de Cadastros",
    ]

    for c in range(len(listaOpcoes)):
        print(f"{c + 1} - {listaOpcoes[c]} ")


def menu():

    while True:
        linhaDiv()
        cabecalho()
        linhaDiv()
        opcoesMenu()
        linhaDiv()

        try:
            op = int(input("Selecione uma opção: "))
        except (ValueError, TypeError):
            print("Opção Invalida! Selecione uma opção: ")
            continue
        if op == 1:
            cadPessoas()
        elif op == 2:
            showPessoas()
        elif op == 3:
            print("Programa Encerrado...")
            break
        elif op == 4:
            limparLog()
        else:
            print("Opção fora do menu. Tente novamente: ")


def cadPessoas():

    with open(raizPasta, "a", encoding="utf-8") as arquivo:

        while True:

            linhaDiv()

            nome = str(input("Informe um nome ou sair para retornar ao menu: ")).strip()

            if nome.lower() == "sair":
                linhaDiv()
                print("Retornando ao menu principal...")
                break
            if nome == "":
                linhaDiv()
                print("Nome vazio ignorado...")
            if nome.isnumeric():
                linhaDiv()
                print("Informe um nome valido!")
                continue
            try:
                idade = int(input("Informe a idade: "))
                if idade <= 0:
                    raise ValueError
            except ValueError:
                linhaDiv()
                print("Idade invalida! Informe uma idade valida: ")
                continue
            linhaDiv()
            arquivo.write(f"{nome} - {idade} anos \n")
            print("Nome salvo com sucesso...")


def showPessoas():

    try:
        with open(raizPasta, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read()
            linhaDiv()
            print("NOMES SALVOS".center(40))
            linhaDiv()
            print(conteudo)
            linhaDiv()

    except FileNotFoundError:
        print("Arquivo não encontrado...")


def limparLog():
    with open(raizPasta, "w", encoding="utf-8") as arquivo:
        pass
    print("Log de cadastros foi resetado...")
