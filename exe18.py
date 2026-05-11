#Faça um Programa que peça uma data no formato dd/mm/aaaa e determine se a mesma é uma data válida.

data = input('Digite uma data no formato dd/mm/aaaa: ')
dia, mes, ano = map(int, data.split('/')) #split('/') — corta a string no / e vira uma lista: ['25', '12', '2024']
                                          #map(int, ...) — converte cada item da lista de texto pra número inteiro
                                          #distribui os 3 variáveis: dia = 25, mes = 12, ano = 2024

dias_mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if mes < 1 or mes > 12:
    print(f'{data} Data inválida: mês inexistente.')
elif mes == 2 and ano % 4 == 0 and dia > 29:
    print(f'{data} Data inválida: dia inexistente.')
elif mes == 2 and ano % 4 == 0:
    print(f'{data} Data válida! Ano bissexto.')
elif dia < 1 or dia > dias_mes[mes - 1]:#mes - 1 é porque a lista começa no índice 0, mas os meses começam no 1
    print(f'{data} Data inválida: dia inexistente.')
else:
    print(f'{data} Data válida!')
    

