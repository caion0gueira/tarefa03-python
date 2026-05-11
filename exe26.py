#Um posto está vendendo combustíveis com a seguinte tabela de descontos:
#Álcool:
#até 20 litros, desconto de 3% por litro
#acima de 20 litros, desconto de 5% por litro
#Gasolina:
#até 20 litros, desconto de 4% por litro
#acima de 20 litros, desconto de 6% por litro Escreva um algoritmo que leia o número de litros vendidos, o tipo de combustível 
#(codificado da seguinte forma: A-álcool, G-gasolina), calcule e imprima o valor a ser pago pelo cliente sabendo-se 
#que o preço do litro da gasolina é R$ 2,50 o preço do litro do álcool é R$ 1,90.

PRECO_ALCOOL = 1.90
PRECO_GASOLINA = 2.50


litros = float(input("Digite a quantidade de litros: "))
tipo = input("Tipo de combustível (A-álcool, G-gasolina): ").strip().upper()

valor_total = 0

if tipo == 'A':
    preco_base = litros * PRECO_ALCOOL
    if litros <= 20:
        valor_total = preco_base * (1 - 0.03)
    else:
        valor_total = preco_base * (1 - 0.05)

elif tipo == 'G':
    preco_base = litros * PRECO_GASOLINA
    if litros <= 20:
        valor_total = preco_base * (1 - 0.04)
    else:
        valor_total = preco_base * (1 - 0.06)

else:
    print("Tipo de combustível inválido!")
    tipo = None #para não imprimir o valor final se houver erro

if tipo:
    print(f"Valor total a pagar: R$ {valor_total:.2f}")