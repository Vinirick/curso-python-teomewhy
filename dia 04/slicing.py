# separei pra ficar mais organizado em outro arquivo 
# para continuar estudando alguns conceitos de listas

# %%
compras = ["vinagre", "azeite", "detergente", "leite", ["carne", "cerveja", "carvão", "linguiça", "refrigerante"]] 

# lista de compras e o ultimo elemento é o "kit churrasco" em forma de lista

# slicing

compras[0:4] # "fatia" uma parte da lista do indice 0 até o 3  

compras[4][0:2] # aqui eu acesso o elemento 5 da variavel compras e dentro dela executo o slicing



# %%

compras[4][-2:] # está pegando o indice -2 e indo até o final da lista

# %%

#compras[start : stop : step] -> é como o slicing trabalha em lista então 
# [1] [5] [2] seria começa no primeire indice para no 5 e vai de 2 em 2 percorrendo essa lista
# se eu usar o ":" eu vou ocultando uma dessas etapas ou seja podemos começar desde o começo ":" ou parar ate o ":" final 

churrasco = compras[4]
churrasco[::2] # navega entre os elementos de 2 em 2

# %%

churrasco[::-1] #inverte a lista 
# %%
