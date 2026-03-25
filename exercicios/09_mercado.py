#Faça um programa que verifique se o item que a pessoa escolheu para comprar na loja está na 
#lista: laranja, cerveja, miojo, carvão, picanha.

# eu fiz esse programa usando o OR agora e o 08_sorveteria.py usei o tipo de lista para ver as condições, 
# são duas maneiras que estava estudando fora do curso para entender essa lógica nesse exercicio 

compra = input("O que você deseja comprar? ")

if compra == "laranja" or compra == "cerveja" or compra == "miojo" or compra == "carvão" or compra == "picanha":
    print("Temos esse item na loja!")
else:
    print("Esse item não está disponível.")