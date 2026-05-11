#Uma fruteira está vendendo frutas com a seguinte tabela de preços:
#                      Até 5 Kg           Acima de 5 Kg
#Morango         R$ 2,50 por Kg          R$ 2,20 por Kg
#Maçã            R$ 1,80 por Kg          R$ 1,50 por Kg
#Se o cliente comprar mais de 8 Kg em frutas ou o valor 
#total da compra ultrapassar R$ 25,00, receberá ainda um desconto de 10% sobre este total. 
#Escreva um algoritmo para ler a quantidade (em Kg) de morangos e a quantidade (em Kg) 
#de maças adquiridas e escreva o valor a ser pago pelo cliente.

kg_morango = float(input("Quantidade de morangos (kg): "))
kg_maca = float(input("Quantidade de maçãs (kg): "))


if kg_morango <= 5:
    preco_morango = kg_morango * 2.50
else:
    preco_morango = kg_morango * 2.20


if kg_maca <= 5:
    preco_maca = kg_maca * 1.80
else:
    preco_maca = kg_maca * 1.50

total_kg = kg_morango + kg_maca
total_pago = preco_morango + preco_maca


if total_kg > 8 or total_pago > 25:
    total_pago = total_pago * 0.90  #aplica 10% de desconto

print("-" * 30)
print(f"Peso total: {total_kg:.2} kg")
print(f"Valor final a pagar: R$ {total_pago:.2f}")
print("-" * 30)