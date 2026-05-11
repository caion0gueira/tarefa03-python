#Faça um programa que faça 5 perguntas para uma pessoa sobre um crime. As perguntas são:
#"Telefonou para a vítima?"
#"Esteve no local do crime?"
#"Mora perto da vítima?"
#"Devia para a vítima?"
#"Já trabalhou com a vítima?" O programa deve no final emitir uma classificação sobre a participação da pessoa no crime. 
#Se a pessoa responder positivamente a 2 questões ela deve ser classificada como "Suspeita", entre 3 e 4 como "Cúmplice" e 5 como "Assassino". 
#Caso contrário, ele será classificado como "Inocente".

print("--- Interrogatório Policial ---")
print("Responda apenas 'sim' ou 'nao'\n")

respostas_positivas = 0

p1 = input("Telefonou para a vítima? ").strip().lower()
p2 = input("Esteve no local do crime? ").strip().lower()
p3 = input("Mora perto da vítima? ").strip().lower()
p4 = input("Devia para a vítima? ").strip().lower()
p5 = input("Já trabalhou com a vítima? ").strip().lower()

if p1 == "sim":
    respostas_positivas += 1
if p2 == "sim":
    respostas_positivas += 1
if p3 == "sim":
    respostas_positivas += 1
if p4 == "sim":
    respostas_positivas += 1
if p5 == "sim":
    respostas_positivas += 1
print("\nResultado da investigação:")
if respostas_positivas == 5:
    print("Classificação: ASSASSINO")
elif respostas_positivas >= 3:
    print("Classificação: CÚMPLICE")
elif respostas_positivas == 2:
    print("Classificação: SUSPEITA")
else:
    print("Classificação: INOCENTE")