#Faça um Programa que peça um número e informe se o número é inteiro ou decimal. Dica: utilize uma função de arredondamento.

numero = float(input("Digite um número: "))

if numero == round(numero): #roud arredonda o numero para inteiro mais proximo 
    print(f"O número {numero} é Inteiro.")
else:
    print(f"O número {numero} é Decimal.")