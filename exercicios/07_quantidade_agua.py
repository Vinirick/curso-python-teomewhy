#Altere o programa anterior para considerar a quantidade de garrafas de água

texto = """ 
        Escolha a sua água para comprar
        (1) Água ineral natural
        (2) Água mineral com gás
"""
opcao = input(texto)

valor_item = 0
if opcao == "1":
   valor_item = 1.5

elif opcao == "2":
    valor_item = 2.5

if valor_item == 0:
    print("Entre com o dado correto!")
else: 
    print("A garrafa é: R$", valor_item)    

qtde = int(input("Quantas garrafas você comprou?"))
valor_total = valor_item * qtde
print("Sua conta deu: ", valor_total)