# %% 
# importa a biblioteca math para usar as funções da biblioteca
import math
# importa somente as funcionalidades "pi" e "e" da bibliteca math 
from math import pi, e
# renomeia math para mh, agora toda vez que chamarmos uma função math podemos chamar com "mh"
import math as mh
# %%
# raiz quadrada
math.sqrt(9)
# %%
# potência
math.pow(2, 4)
# %%
# número de pi (aqui foi usado somente a palavra "pi", pois importamos ela separada no começo desse código)
pi
# número de euler (aqui foi usado somente a palavra "e", pois importamos ela separada no começo desse código)
e
# %%
# aqui está calculando a fatorial de 4 (e está usando o "mh" que foi o apelido definido para chamar as funções da biblioteca math)
print(mh.factorial[4])

