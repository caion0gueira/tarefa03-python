#Faça um programa para a leitura de duas notas parciais de um aluno. O programa deve calcular a média alcançada por aluno e apresentar:
num1 = float(input('Digite a primeira nota: '))
num2 = float(input('Digite a segunda nota: '))
media = (num1 + num2) / 2
if media >= 7.0:
    print(f'Media: {media} - Aprovado')
elif media >= 5.0 and media < 7.0:
    print(f'Media: {media} - Recuperação')    
else:    print(f'Media: {media} - Reprovado')