# %%
# define a função com dois parâmetros fixos (preco e tx_base)
# e **kwargs que vai capturar todos os impostos extras com nome
def calc_imposto(preco:float, tx_base:float, **kwargs):
    # calcula o imposto base → 100 * 0.03 = 3.0
    imposto = preco * tx_base

    # kwargs virou esse dicionário:
    # {'municipio': 0.01, 'estadual': 0.005, 'nacional': 0.001}
    # o for percorre cada chave (nome do imposto)
    for i in kwargs:
        # imprime o nome e a taxa de cada imposto extra
        # municipio 0.01
        # estadual 0.005
        # nacional 0.001
        print(i, kwargs[i])
        # pega o valor da taxa pelo nome (kwargs[i])
        # e vai somando no imposto a cada volta
        # volta 1: imposto += 100 * 0.01  → imposto = 4.0
        # volta 2: imposto += 100 * 0.005 → imposto = 4.5
        # volta 3: imposto += 100 * 0.001 → imposto = 4.6
        imposto += preco * kwargs[i]
    # devolve o imposto total calculado → 4.6
    return imposto    
# %%

# chama a função passando:
# preco=100, tx_base=0.03 → parâmetros fixos
# municipio, estadual, nacional → vão todos pro **kwargs
calc_imposto(100, 0.03, municipio=0.01, estadual=0.005, nacional=0.001)

# nesse exemplo a seguir seria uma outra forma de fazer passando o argumento como uma variável de um dicionário

# impostos_gerais = {
# "municipio": 0.01
# "estadual": 0.005
# "nacional": 0.001 
# }

# calc_imposto(100, 0.03, **impostos_gerais)