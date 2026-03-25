# %%

# o for sempre percorre os elementos de um objeto e como tudo em python é objeto ele percorre qualquer dado que seja interavel em python
# o for percorre qualquer objeto iterável em Python
# (listas, strings, tuplas, dicionários, etc)
# mas não funciona em objetos que não são iteráveis (como int e float)

nome = "Vini"


for letra in nome:
    print(letra)
# %%


# tabuada no estilo a que fiz no "while" só que com "for"

# Guarda o número que vamos usar na tabuada
numero = 2

# Guarda até onde a tabuada vai (até 100)
max_numero = 100

# range(1, 101) gera os números de 1 até 100
# a cada volta do for, o "i" recebe o próximo número da sequência
for i in range(1, max_numero + 1):
    print(numero, "x", i, "=", numero * i)


# Quais números são divisiveis por 4?
# no intervalo [4-100]  ?

for numero in range(4, 101):
    if numero % 4 == 0:
        print(numero)