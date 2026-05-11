#Faça um Programa que leia 2 números e em seguida pergunte ao usuário qual operação ele deseja realizar. O resultado da operação deve ser acompanhado de uma frase que diga se o número é:
#par ou ímpar;
#positivo ou negativo;
#inteiro ou decimal.

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("\nQual operação você deseja realizar?")
print("1 - Soma (+)")
print("2 - Subtração (-)")
print("3 - Multiplicação (*)")
print("4 - Divisão (/)")
operacao = input("Escolha a opção (1/2/3/4): ")

resultado = 0
valido = True

if operacao == '1':
    resultado = num1 + num2
elif operacao == '2':
    resultado = num1 - num2
elif operacao == '3':
    resultado = num1 * num2
elif operacao == '4':
    if num2 != 0:
        resultado = num1 / num2
    else:
        print("Erro: Divisão por zero não é permitida.")
        valido = False
else:
    print("Operação inválida.")
    valido = False

if valido:

    if resultado % 2 == 0:
        par_impar = "Par"
    else:
        par_impar = "Ímpar"

    if resultado >= 0:
        pos_neg = "Positivo"
    else:
        pos_neg = "Negativo"

    if resultado == round(resultado):
        int_dec = "Inteiro"
    else:
        int_dec = "Decimal"
    
    print("-" * 30)
    print(f"Resultado da operação: {resultado}")
    print(f"O número é: {par_impar}, {pos_neg} e {int_dec}.")
    print("-" * 30)