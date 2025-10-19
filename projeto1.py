tarefas = []

def adicionar_tarefa():
    """Adiciona uma nova tarefa à lista"""
    nome = input("Nome da tarefa: ")
    descricao = input("Descrição: ")
    prioridade = input("Prioridade (alta/média/baixa): ")
    categoria = input("Categoria: ")
    
    tarefa = {
        "nome": nome,
        "descricao": descricao,
        "prioridade": prioridade,
        "categoria": categoria
    }
    
    tarefas.append(tarefa)
    print(f"Tarefa '{nome}' adicionada com sucesso!\n")

def listar_tarefas():
    """Lista todas as tarefas"""
    if not tarefas:
        print("Nenhuma tarefa cadastrada.\n")
        return
    
    print("\nLISTA DE TAREFAS")
    for i, tarefa in enumerate(tarefas, 1):
        status = "✓" if tarefa["concluida"] else " "
        print(f"{i}. [{status}] {tarefa['nome']} - {tarefa['prioridade']} - {tarefa['categoria']}")
    print()

def marcar_concluida():
    """Marca uma tarefa como concluída"""
    listar_tarefas()
    
    if not tarefas:
        return
    
    try:
        numero = int(input("Número da tarefa a marcar como concluída: ")) - 1
        if 0 <= numero < len(tarefas):
            tarefas[numero]["concluida"] = True
            print(f"Tarefa '{tarefas[numero]['nome']}' concluída!\n")
        else:
            print("Número inválido.\n")
    except ValueError:
        print("Por favor, digite um número válido\n")

def exibir_por_prioridade():
    """Exibe tarefas filtradas por prioridade"""
    prioridade = input("Digite a prioridade (alta/média/baixa): ").lower()
    
    tarefas_filtradas = [t for t in tarefas if t["prioridade"].lower() == prioridade]
    
    if not tarefas_filtradas:
        print(f"Nenhuma tarefa com prioridade '{prioridade}'.\n")
        return
    
    print(f"\nTAREFAS COM PRIORIDADE {prioridade.upper()}")
    for i, tarefa in enumerate(tarefas_filtradas, 1):
        status = "✓" if tarefa["concluida"] else " "
        print(f"{i}. [{status}] {tarefa['nome']} - {tarefa['categoria']}")
    print()

def exibir_por_categoria():
    """Exibe tarefas filtradas por categoria"""
    categoria = input("Digite a categoria: ")
    
    tarefas_filtradas = [t for t in tarefas if t["categoria"].lower() == categoria.lower()]
    
    if not tarefas_filtradas:
        print(f"Nenhuma tarefa na categoria '{categoria}'\n")
        return
    
    print(f"\nTAREFAS NA CATEGORIA {categoria.upper()}")
    for i, tarefa in enumerate(tarefas_filtradas, 1):
        status = "✓" if tarefa["concluida"] else " "
        print(f"{i}. [{status}] {tarefa['nome']} - {tarefa['prioridade']}")
    print()

def menu():
    """Exibe o menu principal"""
    while True:
        print("GERENCIADOR DE TAREFAS")
        print("1. Adicionar tarefa")
        print("2. Listar todas as tarefas")
        print("3. Marcar tarefa como concluída")
        print("4. Exibir tarefas por prioridade")
        print("5. Exibir tarefas por categoria")
        print("6. Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            marcar_concluida()
        elif opcao == "4":
            exibir_por_prioridade()
        elif opcao == "5":
            exibir_por_categoria()
        elif opcao == "6":
            print("Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente\n")

if __name__ == "__main__":
    menu()