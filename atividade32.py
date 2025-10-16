# O sistema deve ler a média e a frequência do aluno. 
# Ele será aprovado se tiver média ≥ 7 e frequência ≥ 75%.
# Caso contrário, estará reprovado. Mostre a situação final.

media = float(input("Insira sua média: "))

if media >= 7:
    print("Média: Aprovado. ")
   

else:
    print("Média: Reprovado." )

frequencia = int(input("Insira a porcentagem de sua frequência: "))

if frequencia >= 75:
    print("Frequência: Aprovado. ")
    

else:
    print("Frequência: Reprovado. ")
