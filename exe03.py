#Faça um Programa que verifique se uma letra digitada é "F" ou "M". Conforme a letra escrever: 
#F - Feminino, M - Masculino, Sexo Inválido.
print('exercicio 03')

letra = input('Digite uma letra: ').upper() #converte a letra para maiúscula para facilitar a comparação
if letra == 'F':
    print('F - Feminino')
elif letra == 'M':
    print('M - Masculino')
else:
    print('Sexo Inválido')  
