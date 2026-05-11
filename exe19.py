#Faça um Programa que leia um número inteiro menor que 1000 e imprima a quantidade de centenas, dezenas e unidades do mesmo.
#Observando os termos no plural a colocação do "e", da vírgula entre outros. Exemplo:
#326 = 3 centenas, 2 dezenas e 6 unidades
#12 = 1 dezena e 2 unidades Testar com: 326, 300, 100, 320, 310,305, 301, 101, 311, 111, 25, 20, 10, 21, 11, 1, 7 e 16

num = int(input('digite um numero inteiro menor que 1000: '))
centenas = num // 100
dezenas = (num % 100) // 10
unidade = num % 10

c = 'centena' if centenas == 1 else 'centenas'
d = 'dezena' if dezenas == 1 else 'dezenas'
u = 'unidade' if unidade == 1 else 'unidades'

if num >= 1000:
    print(f'{num} é inválido!')
elif centenas > 0 and dezenas > 0 and unidade > 0:
    print(f'{num} = {centenas} {c}, {dezenas} {d} e {unidade} {u}')
elif centenas > 0 and dezenas > 0 and unidade == 0:
    print(f'{num} = {centenas} {c} e {dezenas} {d}')
elif centenas > 0 and dezenas == 0 and unidade > 0:
    print(f'{num} = {centenas} {c} e {unidade} {u}')
elif centenas > 0 and dezenas == 0 and unidade == 0:
    print(f'{num} = {centenas} {c}')
elif centenas == 0 and dezenas > 0 and unidade > 0:
    print(f'{num} = {dezenas} {d} e {unidade} {u}')
elif centenas == 0 and dezenas > 0 and unidade == 0:
    print(f'{num} = {dezenas} {d}')
else:
    print(f'{num} = {unidade} {u}')