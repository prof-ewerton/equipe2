from services.CavaleiroService import (
    create,
    update,
)


class Ui:

    def show(self):

        while True:

            print("\n===== REINO DOS DRAGÕES =====")
            print("1 - Cadastrar cavaleiro")
            print("2 - Listar cavaleiros")
            print("3 - Buscar cavaleiro por ID")
            print("4 - Atualizar cavaleiro")
            print("5 - Excluir cavaleiro")
            print("0 - Sair")

            opcao = input("\nEscolha uma opção: ")

            if opcao == "1":
                self.cadastrar()

            elif opcao == "2":
                self.listar()

            elif opcao == "3":
                self.buscar()

            elif opcao == "4":
                self.atualizar()

            elif opcao == "5":
                self.excluir()

            elif opcao == "0":
                print("Encerrando o programa...")
                break

            else:
                print("Opção inválida!")

    
    def cadastrar(self):

        print("\n===== CADASTRAR CAVALEIRO =====")

        nome = input("Nome: ")
        nivel = input("Nível: ")
        possuiDragao = input("Possui dragão? (s/n): ")
        classe = input("Classe (Guerreiro, Mago ou Paladino): ")

        try:
            id = create(nome, nivel, possuiDragao, classe)

            print(f"\nCavaleiro cadastrado com sucesso! ID: {id}")

        except ValueError as erro:
            print(f"Erro: {erro}")

    
    def listar(self):

        print("\n===== LISTA DE CAVALEIROS =====")

        cavaleiros = read_all()

        if not cavaleiros:
            print("Nenhum cavaleiro cadastrado.")
            return

        for cavaleiro in cavaleiros:

            dragao = "Sim" if cavaleiro[3] else "Não"

            print("--------------------------------")
            print(f"ID: {cavaleiro[0]}")
            print(f"Nome: {cavaleiro[1]}")
            print(f"Nível: {cavaleiro[2]}")
            print(f"Possui dragão: {dragao}")
            print(f"Classe: {cavaleiro[4]}")
    
    def atualizar(self):
        
        print("\n===== ATUALIZAR CAVALEIRO =====")
        
        nome = input("Insira o novo valor de nome: ")
        nivel = input("Insira o novo valor de nível: ")
        possuiDragao = input("Insira o novo valor de possuir dragão: ")
        classe = input("Insira o novo valor de classe (Guerreiro, Mago, Paladino): ")
        
        try:
            id = update(novo_nome, novo_nivel, novo_possuiDragao, novo_classe)
            
            print("\nCavaleiro atualizado")
            
        except ValueError as erro:
            print(f"erro: {erro}")
            