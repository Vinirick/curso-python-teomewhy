# %%
# nome do arquivo que será aberto
nome_arquivo = "historia.txt"
# %%
# # abre o arquivo e já fecha automaticamente quando o bloco terminar
# o "as open_file" é só dar um apelido pra conexão com o arquivo
with open(nome_arquivo) as open_file:
    
    # lê todo o conteúdo e guarda na variável
    conteudo = open_file.read()

print(conteudo)
# aqui o arquivo já foi fechado automaticamente pelo "with"
# %%
# abre o arquivo e guarda a "conexão" na variável open_file
open_file = open(nome_arquivo)
# %%
# lê todo o conteúdo do arquivo e guarda na variável conteudo
conteudo = open_file.read()
print(conteudo)
# %%
# fecha o arquivo — importante sempre fechar após usar
open_file.close()