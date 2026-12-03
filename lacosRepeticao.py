print("-" * 36)
print("Exercicios de Laços de Repetição")
print("-" * 36)

print("\nLaço For/Para\n")

for i in range(10):
    print(f"{i+1}ª volta")
    
print("\nLaços de repetição condicioais\n")
print("- Laço Wilhe;enquanto -")
op1 = 0
while op1 == 0:
    print("Para saltar para o do while digite 1 ou 0 para continuar")
    op1 = int(input("digite 0 ou 1:"))

print("- Laço Do While/enquanto -")
while (True):
    print("Para encerrar o exercício digite 1 ou 0 para continuar")
    op2 = int(input("Digite 0 ou 1:"))
    if op2 == 0: 
        continue
    else:
        print("\nExercicio de Laços encerrado pelo user!")
        break
    

    
    


    