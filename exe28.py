#O Hipermercado Tabajara está com uma promoção de carnes que é imperdível. Confira:
#                      Até 5 Kg           Acima de 5 Kg
#File Duplo      R$ 4,90 por Kg          R$ 5,80 por Kg
#Alcatra         R$ 5,90 por Kg          R$ 6,80 por Kg
#Picanha         R$ 6,90 por Kg          R$ 7,80 por Kg
#Para atender a todos os clientes, cada cliente poderá levar apenas um dos tipos de carne da promoção, 
#porém não há limites para a quantidade de carne por cliente. Se compra for feita 
#no cartão Tabajara o cliente receberá ainda um desconto de 5% sobre o total da compra. 
#Escreva um programa que peça o tipo e a quantidade de carne comprada pelo usuário e gere um cupom fiscal, 
#contendo as informações da compra: tipo e quantidade de carne, preço total, tipo de pagamento, valor do desconto e valor a pagar.

print("--- Hipermercado Tabajara: Promoção de Carnes ---")
print("1 - Filé Duplo")
print("2 - Alcatra")
print("3 - Picanha")

opcao = input("Escolha o tipo de carne (1, 2 ou 3): ")
quantidade = float(input("Quantidade (Kg): "))
cartao_tabajara = input("Compra no cartão Tabajara? (S/N): ").strip().upper()

tipo_carne = ""
preco_total = 0

if opcao == '1':
    tipo_carne = "Filé Duplo"
    if quantidade <= 5:
        preco_total = quantidade * 4.90
    else:
        preco_total = quantidade * 5.80
elif opcao == '2':
    tipo_carne = "Alcatra"
    if quantidade <= 5:
        preco_total = quantidade * 5.90
    else:
        preco_total = quantidade * 6.80
elif opcao == '3':
    tipo_carne = "Picanha"
    if quantidade <= 5:
        preco_total = quantidade * 6.90
    else:
        preco_total = quantidade * 7.80
else:
    print("Opção inválida!")
    exit() #interrompe o programa se a opção for errada

desconto = 0
if cartao_tabajara == 'S':
    tipo_pagamento = "Cartão Tabajara"
    desconto = preco_total * 0.05
else:
    tipo_pagamento = "Dinheiro/Outros Cartões"

valor_a_pagar = preco_total - desconto

print("       CUPOM FISCAL")
print(f"Tipo de Carne:    {tipo_carne}")
print(f"Quantidade:       {quantidade:.2f} Kg")
print(f"Preço Total:      R$ {preco_total:.2f}")
print(f"Tipo de Pagamento: {tipo_pagamento}")
print(f"Valor do Desconto: R$ {desconto:.2f}")
print(f"VALOR A PAGAR:    R$ {valor_a_pagar:.2f}")
