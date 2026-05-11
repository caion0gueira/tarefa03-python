#As Organizações Tabajara resolveram dar um aumento de salário aos seus colaboradores e lhe contraram para desenvolver o programa que calculará os reajustes.
#Faça um programa que recebe o salário de um colaborador e o reajuste segundo o seguinte critério, baseado no salário atual:
#salários até R$ 280,00 (incluindo) : aumento de 20%
#salários entre R$ 280,00 e R$ 700,00 : aumento de 15%
#salários entre R$ 700,00 e R$ 1500,00 : aumento de 10%
#salários de R$ 1500,00 em diante : aumento de 5% Após o aumento ser realizado, informe na tela:
#o salário antes do reajuste;
#o percentual de aumento aplicado;
#o valor do aumento;
# novo salário, após o aumento.

salario = float(input('Digite o salário do colaborador: '))
salario_reajustado = None
percentual = None
valor_aumento = None

if salario <= 280:
    salario_reajustado = salario * 1.2
    percentual = '20%'
    valor_aumento = salario * 0.2
elif salario > 280 and salario <= 700:
    salario_reajustado = salario * 1.15
    percentual = '15%'
    valor_aumento = salario * 0.15
elif salario > 700 and salario <= 1500:
    salario_reajustado = salario * 1.1
    percentual = '10%'
    valor_aumento = salario * 0.1
else:
    salario_reajustado = salario * 1.05
    percentual = '5%'
    valor_aumento = salario * 0.05

print(f'Salário antes do reajuste: R${salario:.2f}')
print(f'Percentual de aumento aplicado: {percentual}')
print(f'Valor do aumento: R${valor_aumento:.2f}')
print(f'Novo salário, após o aumento: R${salario_reajustado:.2f}')
    
