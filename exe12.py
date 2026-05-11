#Faça um programa para o cálculo de uma folha de pagamento, sabendo que os descontos são do Imposto de Renda, que depende do salário bruto (conforme tabela abaixo) 
#e 3% para o Sindicato e que o FGTS corresponde a 11% do Salário Bruto, mas não é descontado (é a empresa que deposita). 
#O Salário Líquido corresponde ao Salário Bruto menos os descontos. O programa deverá pedir ao usuário o valor da sua hora e a quantidade de horas trabalhadas no mês.
#Desconto do IR:
#Salário Bruto até 900 (inclusive) - isento
#Salário Bruto até 1500 (inclusive) - desconto de 5%
#Salário Bruto até 2500 (inclusive) - desconto de 10%
#Salário Bruto acima de 2500 - desconto de 20% Imprima na tela as informações, dispostas conforme o exemplo abaixo. 
#No exemplo o valor da hora é 5 e a quantidade de hora é 220
# Salário Bruto: (5 * 220)        : R$ 1100,00
#       (-) IR (5%)                     : R$   55,00  
#        (-) INSS ( 10%)                 : R$  110,00
#        FGTS (11%)                      : R$  121,00
#        Total de descontos              : R$  165,00
#        Salário Liquido                 : R$  935,00

salario = float(input('Quanto você ganha por hora? '))
horas = float(input('Quantas horas você trabalhou? '))
salario_bruto = salario * horas
IR = None
INSS = None
FGTS = None
total_descontos = None
salario_liquido = None

if salario_bruto <= 900:
    IR = 0
    INSS = salario_bruto * 0.1
    FGTS = salario_bruto * 0.11
    total_descontos = IR + INSS
    salario_liquido = salario_bruto - total_descontos
    print(f'Salario Bruto: R${salario_bruto:.2f}')
    print(f'IR: R$ {IR:.2f} Isento')
    print(f'INSS 10%: R$ {INSS:.2f}')
    print(f'FGTS 11%: R$ {FGTS:.2f}')
    print(f'Total de descontos: R$ {total_descontos:.2f}')
    print(f'Salário Liquido: R$ {salario_liquido:.2f}')
elif salario_bruto > 900 and salario_bruto <= 1500:
    IR = salario_bruto * 0.05
    INSS = salario_bruto * 0.1
    FGTS = salario_bruto * 0.11
    total_descontos = IR + INSS
    salario_liquido = salario_bruto - total_descontos
    print(f'Salario Bruto: R${salario_bruto:.2f}')
    print(f'IR 5%: R$ {IR:.2f}')
    print(f'INSS 10%: R$ {INSS:.2f}')
    print(f'FGTS 11%: R$ {FGTS:.2f}')
    print(f'Total de descontos: R$ {total_descontos:.2f}')
    print(f'Salário Liquido: R$ {salario_liquido:.2f}')
elif salario_bruto > 1500 and salario_bruto <= 2500:
    IR = salario_bruto * 0.1
    INSS = salario_bruto * 0.1
    FGTS = salario_bruto * 0.11
    total_descontos = IR + INSS
    salario_liquido = salario_bruto - total_descontos
    print(f'Salario Bruto: R${salario_bruto:.2f}')
    print(f'IR 10%: R$ {IR:.2f}')
    print(f'INSS 10%: R$ {INSS:.2f}')
    print(f'FGTS 11%: R$ {FGTS:.2f}')
    print(f'Total de descontos: R$ {total_descontos:.2f}')
    print(f'Salário Liquido: R$ {salario_liquido:.2f}')
else:
    IR = salario_bruto * 0.2
    INSS = salario_bruto * 0.1
    FGTS = salario_bruto * 0.11
    total_descontos = IR + INSS
    salario_liquido = salario_bruto - total_descontos
    print(f'Salario Bruto: R${salario_bruto:.2f}')
    print(f'IR 20%: R$ {IR:.2f}')
    print(f'INSS 10%: R$ {INSS:.2f}')
    print(f'FGTS 11%: R$ {FGTS:.2f}')
    print(f'Total de descontos: R$ {total_descontos:.2f}')
    print(f'Salário Liquido: R$ {salario_liquido:.2f}')

