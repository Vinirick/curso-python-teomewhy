# dicionários são um conjunto de pares de uma chave que corresponde a um valor
# ou imagina um dicionário mesmo na qual cada palavra possui um significado

# %%

dados_vini = {"nome": "vini", "filhos":False, "altura": 1.82, "ferramentas":["python", "sql", "pandas"], "cargos":[
    {"nome": "ds jr", "emrpresa": "tapps" }, 
    {"nome": "ds pelno", "empresa": "sas"},
    {"nome": "ds senior", "empresa": "boticario"}, 
    {"nome": "head", "empresa": "globo"},
    ]
    }

print(dados_vini)
type(dados_vini)

dados_vini["nome"] # para acessar o elemento no dicionario tem que colocar o nome da chave -> conceito dicionario "chave: valor"

# %%
print(dados_vini["ferramentas"][-1])  # acessa a chave ferramenta e dentro da lista pega o último elemento
print(dados_vini["cargos"][-1]["empresa"]) #acessa a chave cargos, pega o último elemento da lista e dentro da lista pega a chave empresa 


# as chaves dicionários podem usar o tipo string, int e em casos extremamente raros o float, float quase nunca usam mas o python permite, só não seria uma boa prática
# valores podem ser de qualquer tipo até uma lista ou até como fiz ali acima uma lista com cada elemento sendo um dicionário



# %%

# adicionar um dado novo no dicionário
dados_vini["estado civil"] = "solteiro"
print(dados_vini)

# %%

# método para mostrar as chaves do dicionário (o print aqui é só para mostrar na tela)
print(dados_vini.keys())

# método para mostrar os valores do dicionário
print(dados_vini.values())

# método que retorna uma lista que cada elemento é uma tupla que tem duas posições onde do lado esquerdo é a chave e direito o valor
print(dados_vini.items())
# %%

# for percorre o dicionário ao percorrer o dicionário e a variavel i vai assumir uma chave em dicionários
# o i vai assumir a chave e percorrer todo o dicionário com cada chave ao fazer dados_vini[i] ele vai retornar o que i ta assumindo naquele momento e retornar o valor da chave

for i in dados_vini:
    print(i, "->", dados_vini[i])

# %%
# .items() transforma o dicionário em pares de (chave, valor) a lista de tuplas
# a cada volta do for, "chave" recebe a chave do dicionário e "valor" recebe o valor 

for chave, valor in dados_vini.items():
    print(chave, "->", valor)    
