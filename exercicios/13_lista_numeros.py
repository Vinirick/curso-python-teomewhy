#Escreva um programa que receba uma lista de números do usuário e conte quantas vezes um número específico aparece na lista. 
# Solicite ao usuário um número e exiba a contagem.

# %%
lista = [1, 2, 3, 3, 2, 1, 1, 1, 1, 1, 5, 6, 7, 7, 6, 5]

numero = int(input("Entre com um número: "))

# %%
contador = 0
for i in lista:
    if i == numero:
        contador += 1
 
print("Quantidade de ", numero, ":", contador)


# aqui a explicação ou tentativa de explicação de como o programa funciona
 
# 1) declaramos a variavel do tipo lista e logo abaixo um numero que espera um dado do usuario para armazenar valor do tipo int
# 2) iniciamos um contador = 0 para contar quantas vezes o numero aparece
# 3) for i in lista: vai percorrer todos os elementos da lista repetindo o bloco de execução até acabar com todos os elementos 
# 4) if (se) o i (elemento) for igual o numero digitado pelo usuário vai incrementar + 1 no valor da variável contador
# 5) com tudo percorrido no for vai sair do laço e imprimir a quantidade de números que se repetem

