# Faça um programa que receba 4 alturas usando um laço de repetição e realize a soma dessas alturas.

soma = 0 # valor final
qtde_entradas = 4  # contador de entradas

while qtde_entradas > 0:
    altura = float(input("Entre com a altura: "))
    soma += altura # soma = soma + altura
    qtde_entradas -= 1 # qtde_entradas = qntde_entradas - 1


print("Soma das alturas: ", soma)


