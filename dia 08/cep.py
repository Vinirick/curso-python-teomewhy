# %%

import requests # biblioteca para fazer requisições web (buscar dados de APIs)
import json     # biblioteca para trabalhar com arquivos e dados no formato JSON

from tqdm import tqdm  # importa a barra de progresso, com tqdm — você vê o progresso em tempo real e alguns estatística como quanto tempo demorou para carregar a lista dos ceps
import pandas as pd  # # importa a biblioteca Pandas e dá o apelido "pd"
# pd é uma convenção universal do mercado — todo mundo usa assim
# %%
# lista com os CEPs que queremos consultar
# cada CEP é uma string separada por vírgula
ceps = [
    "01519000",
    "13329120",
    "21870370",
    "14400760",
    "21645522",
    "13600110",
    "21051090",
    "09656000",
    "53420160",
    "01311902",
    "13476863",
    "19060100",
    "58038200"
]
# %%

# URL da API ViaCEP — o {cep} é um placeholder que será substituído
# a cada volta do for pelo CEP atual da lista
url = "https://viacep.com.br/ws/{cep}/json/"

# lista vazia que vai receber os dados de cada CEP consultado
dados = []

# percorre cada CEP da lista um por um
for i in tqdm(ceps):
    # faz a requisição na API substituindo o {cep} pelo CEP atual
    # exemplo: https://viacep.com.br/ws/01519000/json/
    resposta = requests.get(url.format(cep=i))
    # verifica se a requisição foi bem sucedida
    # status_code 200 = sucesso, qualquer outro = erro
    if resposta.status_code == 200:
        # converte a resposta de JSON pra dicionário Python
        # e adiciona na lista de dados
        dados.append(resposta.json())

dados
# %%
# converte a lista de dicionários "dados" em uma tabela (DataFrame)
# DataFrame é a estrutura principal do Pandas — funciona como uma planilha Excel
dataset = pd.DataFrame(dados)
dataset
# %%
# imprime os dados no terminal
print (dados)
# abre (ou cria) o arquivo ceps.json para escrita
# encoding='utf-8' → garante que acentos e caracteres especiais sejam salvos corretamente
with open("ceps.json", "w", encoding='utf-8') as open_file:
    # salva a lista "dados" dentro do arquivo JSON
    # ensure_ascii=False → mantém acentos como são (ã, ç, é...)
    # indent=4 → formata o arquivo com recuo de 4 espaços (fica legível)
    json.dump(dados, open_file, ensure_ascii=False, indent=4)
# %%
