# %%

# aqui para fim didático para entender o que é e como funciona uma tupla, é assim que uma lista funciona ela é totalmente mutável
dados_vini = ["Vini", "Data scientist", 1.82]
print(dados_vini)

dados_vini.append("3600.00")
print(dados_vini)

# %%

# tuplas podem ser declaradas entre parenteses ou sem o parenteses
# tupla_vini = "Vini", "Data scientist", 1.82, 3600.00

# tupla é basicamente uma lista que imutável ou seja não permite mudanças nelas como adicionar elementos, modificar, etc...

tupla_vini = ("Vini", "Data scientist", 1.82, 3600.00, ["python", "sql", "pandas"])
print(type(tupla_vini))

# aqui da certo fazer a mutação da tupla porque estou acessando a lista que está dentro da tupla
tupla_vini[-1].append("estatística")
print(tupla_vini)
# %%

# isso aqui irá dar erro porque aqui estamos tentando alterar o elemento do primeiro indice da tupla
tupla_vini[0] = 28
# %%
