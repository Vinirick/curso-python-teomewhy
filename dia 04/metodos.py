# %%

idades = []

while True:
    idade = input("Entre com a idade:")

    if idade == "":
        break

    idades.append(int(idade)) # esse é o método utilizado para adicionar um elemento no final da lista


print(idades)

media = sum(idades)/ len(idades)
minimo = min(idades)
maximo = max(idades)
qtde = len(idades)

print("Média: ", media)
print("Minimo: ", minimo)
print("Máximo: ", maximo)
print("Quantidade: ", qtde)
# %%
