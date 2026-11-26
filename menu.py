# Criar menu de sistema que so encerra a app quando o usuário escolher

print("-" * 26)
print("| .: Menu de Sistema :. |")
print("-" * 26)


while (True): #Faz primeiro e testa depois
    print("1 - Cadastrar")
    print("2 - Editar") 
    print("3 - Deletar")
    print("4 - Exibir")
    print("9 - Sair")
    try: 
        op_menu = int(input("Digite a opção desejada: "))# Try e o tratamento de erro/exceção primeiro avalia ele
    except ValueError:
        print("Erro: opção inválida! Tente novamente")
        continue
    #verifica opçãoes do menu
    if op_menu > 4 and  op_menu < 9 or op_menu > 9 or op_menu <1:
        print("Erro: Esta opção é inválida! tente novamente.")
        continue
    
    match op_menu: #em piseudocodigo seria o escolha
        case 1:
            print("Iniciar Cadastro")
        case 2:
            print("Editar Cadastro")
        case 3:
            print("Deletar Cadastro")
        case 4:
            print("Listar Cadastro")
            
    
    if op_menu != 9: # teste de repetiçaõ do while 
        continue
    else: 
        print("\nApp encerrado pelo usuário!\n")
        break 
    
