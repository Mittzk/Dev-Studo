import os

materias = {}


def limpar_console():
    os.system('cls' if os.name == 'nt' else 'clear') # limpar console no linux e windows.


def cadastrar_materia():
    limpar_console()
    assuntos = []

    print("=" * 20)
    print("CADASTRO DE MATÉRIAS")
    print("=" * 20)

    nome_materia = input("Digite o nome da matéria: ").strip().lower()

    while True:

        adicionar_assunto = input("\nDigite o assunto: ")
        assuntos.append(adicionar_assunto)

        try:
         print("\nDeseja adicionar outro assunto?")
         op = int(input("\n[1] Sim | [2] Não: "))
         
        except ValueError:
            print("ERRO. Digite um número válido")

        match(op):

            case 1:
                limpar_console()
                continue
            case 2:
                limpar_console()
                break
            case _: 
                print("ERRO. Digite uma opção válida ([1] Sim | [2] Não)")

    materias[nome_materia] = assuntos
    print("Matéria cadastrada com sucesso.")
    input("Clique ENTER para voltar...")



def listar_materia():
    limpar_console()

    print("=" * 20)
    print("Matérias".center(20))
    print("=" * 20) 
    if not materias:
        print("Nenhuma matéria encontrada.")
    else:
        for materia, assuntos in materias.items():
            print(f"\nMatéria: {materia}")
            for assunto in assuntos:
                print(f"- {assunto}")   
    input("Clique ENTER para voltar...")


def pesquisar_materia():
    limpar_console()
    while True:

        
        print("=" * 20)
        print("Pesquisar Matérias")
        print("=" * 20)

        print("[1] Pesquisar Matérias")
        print("[0] Voltar")

        try:
            op = int(input("Escolha uma opção: "))

            match(op):

                case 1:
                    limpar_console()
                    procurar_materia = input("Digite o nome da Matéria: ").strip().lower()

                    if procurar_materia in materias:
                        limpar_console()
                        print(f"\nMatéria: {procurar_materia}")
                        for assunto in materias[procurar_materia] :
                            print(f"- {assunto}")
                    else:
                        limpar_console()
                        print("Matéria não encontrada.")
                        print("\nDeseja adicionar essa matéria?")

                        adicionar = int(input("\nDigite [1] sim | [2] Não: "))

                        if adicionar == 1:
                            cadastrar_materia()
                            limpar_console()
                            continue
                        elif adicionar == 2:
                            break
                        else:
                            print("\nERRO. Digite um número vailido")

                    input("Clique ENTER para continuar...")
                case 0:
                    limpar_console()
                    break

                case _:
                    limpar_console()
                    print("ERRO. Digite um número válido\n")
        except ValueError:
            limpar_console() 
            print("ERRO. Digite o valor das opções abaixo\n")
        

def excluir_materia():
    limpar_console()

    materia_excluir = input("Digite nome da matéria para excluir: ").strip().lower()

    if materia_excluir in materias:
        confirme = input("\nTem certeza que deseja excluir?  Sim | Não: ").lower()

        if confirme in ["sim", "s"]:
            del materias[materia_excluir]
            print("\nMatéria excluída com sucesso")
        else:
            print("\nOpção cancelada.")
    else:
        print("\nMatéria não encontrada")
        

    input("Clique ENTER para continuar...")

while True:

    limpar_console()

    print("=" * 20)
    print("MENU DEVSTUDO".center(20))
    print("=" * 20)
    print("""1. Cadastrar Matérias
2. Listar Matérias
3. Pesquisar Matéria
4. Excluir Matéria
5. Fechar Programa""")
    print("==" * 10)

    try:
        opcao = int(input("Escolha uma opção: "))

        match(opcao):

            case 1:
                cadastrar_materia()
            case 2:
                listar_materia()
            case 3:
                pesquisar_materia()
            case 4:
                excluir_materia()
            case 5:
                break
            case _:
                print("\nErro: Digite um número válido.")
                input("Clique ENTER para continuar...")
    except ValueError as e:
        print(f"Erro: {e}")
