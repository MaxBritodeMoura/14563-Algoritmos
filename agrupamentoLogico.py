#criar um algoritmo que receba 4 notas em um vetor,
#receba a freq. do aluno, nome do aluno. 
#Realize a média, e avalie para ser aprovado a média  >=7 e
#freq. >=75%, avaliar se reprovou por falta ou por nota e
#ao final apresentar resultado.

print(".:Sistema de Notas:.")

notas=[] #atribui vetor a variavel notas 

nome = input("Digite o nome do aluno:") # ler valor  através entrada  do console 

for i in range(4):  #laço de repetição de 4 voltas in e para até é i e incrementar
    #variavel nota recebe valor decimal
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota) #vai percorrer a nota zero Add nota ao final do vetor notas 

freq = float (input("Digite a a freq. do aluno:"))

media = sum(notas) / len(notas) 
# sum soma notas e len pega o tamanha do vetor

# avaliar resultado final com média e freq.
if media >= 7 and freq>=75: # se uma das duas não for verdadeiras ele olha a outra elif
    resultado = "aprovado"
elif freq < 7:
    resultado = "reprovado por falta"
else:
    resultado = "reprovado por nota"

print("\n--- Resultado Final ---")
print(f"Aluno: {nome}")
print(f"Média: {media:.2f}")
print(f"Frequência: {freq:.1f}%")
print(f"Situação final: {resultado}")
