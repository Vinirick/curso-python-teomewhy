#Faça o programa de uma sorveteria, onde o usuário pode escolher:
#Tipo de sorvete: casquinha (R$1,00), cascão (R$2,50), cestinha (R$4,00)
#Sabor do sorvete: morango, creme, chocolate
#Cobertura: Caramelo (R$1,50), morango (R$1,50), chocolate (R$1,50), sem cobertura (R$0,00)
#Apresente o valor a ser pago

tipo_sorvete = input("Escolha o seu tipo de sorvete: (casquinha), (cascão), (cestinha)")
sabor_sorvete = input("Escolha um sabor de sorvete (morango), (creme), (chocolate)")
cobertura = input("Escolha sua cobertura, se quiser: (caramelo), (morango), (chocolate)")

valor_item = 0
if tipo_sorvete == "casquinha":
    valor_item = 1.0

elif tipo_sorvete == "cascão":
    valor_item = 2.5

elif tipo_sorvete == "cestinha":
    valor_item = 4.0    

else: 
    print("Digite um dado correto!")

valor_cobertura = 0
if cobertura in ["caramelo", "morango", "chocolate"]:
    valor_cobertura = 1.5

valor_total = valor_item + valor_cobertura

print("O seu sorvete deu R$", valor_total)



    