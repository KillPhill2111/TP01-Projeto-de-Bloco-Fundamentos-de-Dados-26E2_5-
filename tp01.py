#0. Lista bases onde ocorreram as modificações
tarefas_a_fazer=[
    {'id':0, 'descricao':"Assistir aulas de Projeto de bloco", 'data_criacao':'17-05-26','concluida':False,'prazo':'19-05-26','urgencia':'urgente'},
    {'id':1, 'descricao':"Finalizar tp de Projeto de bloco", 'data_criacao':'17-05-26','concluida':False,'prazo':'19-05-26','urgencia':'urgente'}

]
tarefas_concluidas=[

]
# 1- declaração da principais funções:
#1.1 Adicionar tarefas:

def adcionarTarefa(descr, data_criacao,prazo, urgencia ):
    id=len(tarefas_a_fazer) +len(tarefas_concluidas)
    concluida=False
    tarefas_a_fazer.append({'id':id,'descricao':descr, 'data_criacao':data_criacao,'concluida':concluida,'prazo':prazo,'urgencia':urgencia})
    print("*"*15)
    for tarefas in tarefas_a_fazer:
        print(tarefas)
    print("*"*15)


#1.2 Apagar tarefas:
def apagarTarefa():
    opcao=input("Apagar tarefa de qual lista ? [A fazer:1; Concluidas:2]")
    if opcao=='1':
        lista_escolhida=tarefas_a_fazer
        nome_lista="A fazer"
    elif opcao=='2':
        lista_escolhida=tarefas_concluidas
        nome_lista="Concluidas"
    else:
        print("Opção invalida!")
        return
    if len(lista_escolhida)==0:
        print(f"\nA lista {nome_lista} esta vazia, não há nada a ser excluido!")
        return
    print(f"\n Tarefas na lista {nome_lista}: ")
    for tarefa in lista_escolhida:
        print(f"\n ID: {tarefa['id']} | {tarefa['descricao']}")
    print("-"*35 + "\n")

    id_deletar=int(input("Entre com o id da tarefa que vc pretende excluir: "))

    tarefa_encontrada=None
    for tarefa in lista_escolhida:
        if tarefa['id']==id_deletar:
            tarefa_encontrada=tarefa
            break
    if tarefa_encontrada:
        lista_escolhida.remove(tarefa_encontrada)
        print("\n" + "*"*15)
        print(f"Sucesso! Tarefa '{tarefa_encontrada['descricao']}' apagada.")
        print("*"*15)
    else:
        print("Erro, tarefa não encontrada na lista indicada.")



#1.3 Marcar tarefas como cocluida
def marcarConcluida():
    if len(tarefas_a_fazer)==0:
            print("Não há tarefas a serem realizadas")
            for tarefasRealizadas in tarefas_concluidas:
                print("===="*10)
                print(tarefasRealizadas)
                print("===="*20)
                break
    else:
        print("----Tarefas pendentes")

        for tarefasAfazer in tarefas_a_fazer:
            print(f" ID: {tarefasAfazer['id']} ||| Decrição: {tarefasAfazer['descricao']}")
            print("*"*30)
        idConcluida=int(input("Entre com o id da tarefa que foi concluida: "))

        tarefa_para_mover=None

        for tarefa in tarefas_a_fazer:
            if tarefa['id']==idConcluida:
                tarefa_para_mover=tarefa
                break

        if tarefa_para_mover:
                tarefa_para_mover['concluida']=True
                tarefas_a_fazer.remove(tarefa_para_mover)
                tarefas_concluidas.append(tarefa_para_mover)
                print(f"\nA tarefa {tarefa_para_mover['descricao']} foi colocada na lista de tarefas concluidas!")
        else:
            print("\nErro: tarefa não encontrada na lista de tarefas a fazer")    


#2. entrar no loop principal onde o programa irá rodar:
menu_texto="""
    Entre com uma opção para as listas: 
    [1-adcionar tarefas na lista a fazer]
    [2- Mostrar as listas de tarefas a serem feitas e já realizadas]
    [3- Marcar alguma tarefa concluida, da lista de tarefas a fazer]
    [4- Remover tarefa de uma das Listas: Tarefas a fazer ou tarefas concluidas]
    [5- Encerrar execução do programa]
    ==>Opção: """
opcaoEntrada=input(menu_texto)
while True:
    if opcaoEntrada=="1":
        print("Entre com as informações para adionar as tarefas")
        descr=input("Entre com a descrição da tarefa: ")
        data_criacao=input("entre coma data de criação da tarefa [dd-mm-AA]: ")
        prazo=input("Entre com a data final de conclusão [dd-mm-AA]: ")
        urgencia=input("Entre coma urgencia de conclusão: urgente/ não urgente: ")
        adcionarTarefa(descr,data_criacao,prazo,urgencia)

        opcaoEntrada=input(menu_texto)

    elif opcaoEntrada=="2":
        print("Tarefas a fazer:")
        for tarefa01 in tarefas_a_fazer:
            print("===="*10)
            print(tarefa01)
            print("===="*20)
        print("Tarefas concluidas: ")
        for tarefa02 in tarefas_concluidas:
            print("===="*10)
            print(tarefa02)
            print("===="*20)
        opcaoEntrada=input(menu_texto)
        
    elif opcaoEntrada=="3":
        marcarConcluida()
        opcaoEntrada=input(menu_texto)
    
    elif opcaoEntrada=="4":
        apagarTarefa()
        print('---'*15)
        for tarefa in tarefas_a_fazer:
            print(f"\n ID: {tarefa['id']} | {tarefa['descricao']}")
        opcaoEntrada=input(menu_texto)

    elif opcaoEntrada=="5":
        print("--------ENCERRANDO O PROGRAMA---------")
        break   


    







