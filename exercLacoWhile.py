#Criar algoritmo que leia um numero inteiro, enquanto este 
# numero == impar leia novamente e só encerra quando o numero for Par.

while (True):
    numero = int(input("Digite um número inteiro: "))
    if numero % 2 == 0:
        print(f"O número {numero} é par. Programa encerrado")
        break
    else:
        print(f"O número {numero} é impar. Tente novamente.")
        
        