# %%

# texto que será escrito no arquivo
txt = "linha nova do meu texto"
# nome do arquivo que será aberto
nome_arquivo = "historia_02.txt"

# mode="a" → append (adiciona ao final do arquivo sem apagar o que já tem)
# anteriormente foi usado mode="w" → write (cria o arquivo ou sobrescreve tudo)
# agora com mode="a" o texto novo é adicionado DEPOIS do texto que já existia
with open(nome_arquivo, mode="a") as open_file:
    # escreve o texto no arquivo
    open_file.write(txt)
# %%
