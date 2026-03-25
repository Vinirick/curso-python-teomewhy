# %%

def juros_compostos(aporte:int, taxa:float, anos:int)->float: # type hints --> eles são um recurso do python que permite especificar os tipos de dados esperados para variáveis, argumentos e valores de retorno
                                                       # aqui usei 3 parâmetreos diferentes usando o ":" e o tipo de dado na frente para ele esperar que entrem com esse tipo de dado

    # a string abaixo chama-se docstring e serve para documentar a função com o seu propósito, parâmetros e retorno
    # diferente de comentários como esse , elas permanecem em tempo de execução e podem ser acessadas para lerem a documentação da função usada

    """juros compostos serve para calcular o retorno financeiro a partir de um aporte""'
 deve-se considerar o valor, a taxa de juros atual e o tempo (em anos) para cálculo do valor a ser retornado
 
 aporte: um número inteiro, que represente o valor em R$
 taxa: um número float entre 0 e 1 ue represente o valor da taxa de juros
 anos: um número inteiro >= 1 que representa o tempo que o investimentos terá liquidez
 """
    return aporte * (1 + taxa) ** anos
# %%

juros_compostos(1000, 0.13, 4) # foi colocado os valores na ordem que foi passado os parâmetros
juros_compostos(taxa=0.14, anos=6, aporte=1500) # assim pode colocar fora da ordem do parâmetro que irá funcionar 
# %%
