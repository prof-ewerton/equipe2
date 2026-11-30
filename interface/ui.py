from database.dragon_dao import DAO
from services.dragon_service import Service
from database.connection import get_db_connection
from entities.dragon import Dragon

class Ui:

    def __init__(self):

        self.MENU_OPTIONS = [
            (1, "Dragão", self.menu_dragons),
        ]

    def show(self):
        while True:
            print("\n===== Reino dos Dragões =====")

            # Exibe as opções dinamicamente
            for number, description, action in self.MENU_OPTIONS:
                print(f"{number} - {description}")

            print("0 - Sair")

            option = input("Escolha uma opção: ")

            if option == "0":
                print("Encerrando...")
                break

            selected = False

            for item in self.MENU_OPTIONS:
                if str(item[0]) == option:
                    item[2]()
                    selected = True
                    break
            
            if not selected:
                print("Opção inválida. Tente novamente.")

    def menu_dragons(self):
        connection = get_db_connection()
        dao = DAO(connection)
        service = Service(dao)
        
        while True:
            print("\n===== Reino dos Dragões =====")
            print("= Dragão ==")
            print("1 - Cadastrar Dragão")
            print("2 - Deletar Dragão")
            print("3 - Deletar grupo de dragões")
            print("4 - Listar Dragões")
            print("0 - Sair")
            
            opcao = int(input("\nUsuário: ").strip())
            if opcao == 0:
                break
            
            elif opcao == 1:
                lore = ""
                idade = 0
                voa = False
                tipo = "Fogo"
                
                while True:
                    l = input("\nLore do dragão: ").strip()
                    if l == "":
                        print("\nA lore não pode estar vazia.")
                    else:
                        lore = l
                        break
                while True:
                    try:
                        i = int(input("\nIdade do dragão: ").strip())
                    except:
                        print("\nDigite um número, e que seja maior que zero.")
                        continue
                        
                    if i < 0:
                        print("\nDigite uma idade válida.")
                    else:
                        idade = i
                        break
                        
                while True:
                    print("\nO Dragão é capaz de voar? ")
                    v = input(" (s/n)").lower().strip()
                    
                    if v == "s" or v == "sim":
                        voa = True
                        break
                    elif v == "n" or v == "não" or v == "nao":
                        voa = False
                        break
                    else:
                        print("\nDigite uma opção válida.")
                
                while True:
                    t = input("\nO Dragão é de gelo, fogo ou ar? ").lower().strip()
                    
                    if t == "gelo" or t == "fogo" or t == "ar":
                        tipo = t
                        break
                    else:
                        print("\nDigite um tipo válido.")
                
                dragon = Dragon(lore, idade, voa, tipo)
                service.create(dragon)
                    
            elif opcao == 2:
                while True:
                    try:
                        id = int(input("Id do dragão a ser deletado: "))
                        break
                        
                    except:
                        print("Digite um número inteiro.")
                        
                service.delete(id)
            
            elif opcao == 3:
                print("Atributos para exclusão em grupo: ")
                print("| 1 - Tipo| 2 - Voador ou não | 3 - Idade |")
                
                while True:
                    try:
                        escolha = int(input("Usuário: "))
                        
                        if escolha == 1:
                            tip = input("Tipo: **(gelo, fogo ou ar)** ")
                                
                            if tip == "gelo" or tip == "fogo" or tip == "ar":
                                service.contar("tipo", tip, "")
                                cont = int(input("Deseja continuar? (1 - sim / 2 - não): "))
                                
                                if cont == 1:
                                    service.delete_by_type(tip)
                                else:
                                    print("Operação cancelada.")
                                
                                break
                            else:
                                print("Tipo inválido.")
                            
                        elif escolha == 2:
                            print("Deletar que categoria?")
                            print("| 1 - Voa | 2 - Não voa |")

                            try:
                                voo = int(input("Usuário: "))
                            except ValueError:
                                print("Digite um número inteiro.")

                            if voo == 1:
                                voador = True
                            elif voo == 2:
                                voador = False
                            else:
                                print("Opção inválida.")

                            service.contar("voa", voador, "")
                            
                            cont = int(input("Deseja continuar? (1 - sim / 2 - não): "))

                            if cont == 1:
                                service.delete_by_flyer(voador)
                            else:
                                print("Operação cancelada.")

                            break
                            
                        elif escolha == 3:
                            while True:
                                while True:
                                    try:
                                        valor = int(input("Idade: "))
                                        break
                                    except:
                                        print("Digite um número inteiro.")
                                    
                                    if idade > 0:
                                        break
                                    else:
                                        print("Digite um número maior que zero.")
                                
                                print("Como agrupar os Dragões por idade? ")
                                print("| 1 - Maior que | 2 - Menor que | 3 - Igual |")
                                
                                try:
                                    idads = int(input("Usuário: "))
                                except:
                                    print("Digite um número inteiro.")
                                    
                                if idads == 1:
                                    service.contar("idade", valor, "maior que")
                                    cont = int(input("Deseja continuar? (1 - sim / 2 - não)"))
                                    
                                    if cont == 1:
                                        service.delete_by_age(valor, "maior que")
                                        break
                                    else:
                                        print("Operação cancelada")
                                        break
                                    
                                    break
                                    
                                elif idads == 2:
                                    service.contar("idade", valor, "menor que")
                                    cont = int(input("Deseja continuar? (1 - sim / 2 - não)"))
                                    
                                    if cont == 1:
                                        service.delete_by_age(valor, "menor que")
                                        break
                                    else:
                                        print("Operação cancelada")
                                        break
                                    
                                    break
                                
                                elif idads == 3:
                                    service.contar("idade", valor, "igual")
                                    cont = int(input("Deseja continuar? (1 - sim / 2 - não)"))
                                    
                                    if cont == 1:
                                        service.delete_by_age(valor, "igual")
                                        break
                                    else:
                                        print("Operação cancelada")
                                        break
                                    
                                    break
                                
                                else:
                                    print("Opção inválida.")
                                
                        else:
                            print("Selecione uma opção válida.")
                            
                    except:
                        print("Digite um número inteiro.")
            
            elif opcao == 4:
                service.list()
            
            else:
                print("\nSelecione uma opção válida.")
                
                