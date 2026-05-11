#Faça um Programa que verifique se uma letra digitada é vogal ou consoante.
letra = input('Digite uma letra: ').upper()
if letra in 'AEIOU':
    print('A letra digitada é uma vogal.')
elif letra in '0123456789':
    print('você digitou um numero não uma letra seu burro!!!!')
else :
    print ('A letra digitada é uma consoante.')