# Solicite ao usuário o nome de uma fruta e exiba o preço correspondente.
# Maçã: R$1,50 Banana: R$2,75 Uva: R$1,90 Pera: R$1,25 Laranja: R$0,65
# Limão: R$1,25 Goiaba: R$2,15 Abacaxi: R$3,20 Jaca: R$5,80

fruta = input("Digite uma fruta: ")

frutas = {
    "Pera": "R$1,25",
    "Goiaba": "R$2,15",
    "Abacaxi": "R$3,20",
    "Jaca": "R$5,80",
    "Laranja": "R$0,65",
    "Limão": "R$1,25",
    "Maçã": "R$1,50",
    "Banana": "R$2,75",
    "Uva": "R$1,90",
}

if fruta in frutas:
    print(frutas[fruta])
else:
    print("Entre com um valor correto")


# explicação do código usei dicionário para colocar os valores correspondente a cada fruta
# fiz a condição if com o valor de fruta que o usuário digitou para verificar se tem ele no dicionário frutas
# depois imprimi o valor da fruta usando print(frutas[fruta]) acessando a chave do dicionário e uma chave da fruta para mostrar o valor

# sem isso o outro método iria ser um monte de if elif exigindo mt processamento e um código ruim para leitura 