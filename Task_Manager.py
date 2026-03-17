#Armazenar Tarefas (por enquanto em memoria)
tarefas =[]

#loop infinito até o usuário escolher sair
while True:
    #exibir menu
    print ("\n=== TASK MENAGER V1.0 ===")
    print ("1- Criar tarefa")
    print ("2- Liostar tarefas")
    print ("3- Sair")

    opcao = input ("\nEscolhauma opção: ")

    #Validar entrada
    if opcao not in ["1", "2", "3"]
    print (" X opção inválida! Digite 1, 2 ou 3")
    continue

#Processar opção
if opcao == "1":
    # Subfunção: criar tarefa
    nome = input( "Nome da tarefa: ")
    if nome.trip(): # Validar que não está vazio
        tarefas.append (nome)
        print (f"✔ Tarefa'{nome}' criada com sucesso!")
        else:
            print(" X Nome da tarefa não podeser vazio!")

            elif opcao == "2":
                # subfunção: listar  tarefas
                if len(tarefas) == 0:
                    print (" 🐱‍💻 Nenhuma tarefa registrada ainda"
                else:
                    print ("\n Suas tarefas:" )
                    for i, tarefa in enumeratw( tarefas, 1):
                        print(f" {i}. {tarefa}")
            elif opcao == "3":
                # Subfunção: sair
                print (" Até logo)")