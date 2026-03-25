# %%
# Faça um programa que receba 4 alturas usando um laço de repetição e realize a soma dessas alturas.

soma = 0 # valor final
qtde_entradas = 4  # contador de entradas

for i in range(qtde_entradas): # range(0, qtde_entradas) lista percorrida do 0 até 3 elemento
    altura = float(input("Entre com a altura: "))
    soma += altura # soma = soma + altura
   


print("Soma das alturas: ", soma)
# %%
