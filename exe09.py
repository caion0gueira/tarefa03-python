#Faça um Programa que leia três números e mostre-os em ordem decrescente.
num1 = int(input('digite um numero inteiro: '))
num2 = int(input('digite um numero inteiro: '))
num3 = int(input('digite um numero inteiro: '))

if num1 > num2 and num1 > num3: 
    if num2 > num3:              
        print(num1)
        print(num2)
        print(num3)
    else:
        print(num1)
        print(num3)
        print(num2)
elif num2 > num1 and num2 > num3:
    if num1 > num3:
        print(num2)
        print(num1)
        print(num3)
    else:
        print(num2)
        print(num3)
        print(num1)
else:
    if num1 > num2:
        print(num3)
        print(num1)
        print(num2)
    else:
        print(num3)
        print(num2)
        print(num1) 