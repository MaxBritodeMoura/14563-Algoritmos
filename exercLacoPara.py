# Criar algoritmo que leia 3 nomes e imprima todos após a leitura

nomes = []

for i in range(3):
    nome = input(f"Digite o {i + 1}º nome: ")
    nomes.append(nome)

print("Nomes informados:")
for nome in nomes:
    print(nome)
    
