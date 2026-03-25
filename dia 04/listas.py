# %%

# uma maneira de definir listas 
idades = [17, 25, 42, 43, 35, 39, 22]

print(idades)

print("soma das idades:", sum(idades))
print("tamanho da lista de idades: ", len(idades) )
print("média das idades: ", sum(idades)/len(idades))
print("menor idade:", min(idades))
print("maior idade: ", max(idades))
# %%
vini = ["Vini", "Rick", 26, True, 1.82, ["caderno", "microfone", "alexa", "controle"]]
print(vini)

type(vini)


# nome
print(vini[0])

# altura 
print(vini[4])


print(vini[6][0]) # retorna o 6 elemento da lista que no caso é uma lista 
                  # e pega acesso ao 1 primeiro elemento dessa lista dentro da lista que é o indice 0

objetos_mesa = vini[6]
primeiro_objeto =  objetos_mesa[0] # essas 3 linhas de codigo é bascicamente o funcionamento
print(primeiro_objeto)             # do que acontece no codigo acima "print(vini[6][0])"   


tamanho = len(vini) # len() conta quantos itens existem na lista
pos = tamanho - 1 # listas em Python começam no índice 0, então o último item é sempre tamanho - 1
objetos_mesa = vini[pos] # # agora acessamos um item DENTRO da lista interna
                        # vini[5] pega a lista interna, e [0] pega o primeiro item dela: "caderno"

vini[pos][len(objetos_mesa) - 1] # vini[pos] → acessa a posição 'pos' dentro da lista vini
                                 # [len(objetos_mesa) - 1] → dentro do que foi acessado, pega o último item
                                 #len() conta o tamanho, e -1 porque o índice começa em 0

vini[-1][-1] # aqui pega o ultimo elemento da lista e o ultimo elemento da lista interna 
             # todo o codigo acima é para explicar porque fazemos "-1" para acessar o último elemento
# %%

