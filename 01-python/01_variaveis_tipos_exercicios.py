# Exercício 01 — Cadastro de cliente
# Crie variáveis para armazenar as seguintes informações:
#-------------------------------------------
#          Campo	    |      Valor       |
#-------------------------------------------
# ID do cliente	        |    1002          |
# Nome	                |    Empresa Alfa  |
# Segmento	            |    Tecnologia    |
# Receita anual	        |    250000.75     |
# Cliente ativo	        |    Verdadeiro    | 
# Data de cancelamento	|    Nulo          |
#------------------------------------------|
# Objetivo: exibir todos os valores e seus respectivos tipos de dados.

print("Resposta exercício 01 — Cadastro de cliente \n")

id_cliente = 1002
nome_cliente = "Empresa Alfa"
segmento = "Tecnologia"
receita_anual = 250000.75
cliente_ativo = True
data_cancelamento = None

print(f"ID do cliente: {id_cliente}", type(id_cliente))
print(f"Nome: {nome_cliente}", type(nome_cliente))
print(f"Segmento: {segmento}", type(segmento))
print(f"Receita anual: {receita_anual}", type(receita_anual))
print(f"Cliente ativo: {cliente_ativo}", type(cliente_ativo))
print(f"Data de cancelamento: {data_cancelamento}", type(data_cancelamento))

print("-----------------------------------------------------------------------------")

# Exercício 02 — Conversão de dados
# Você recebeu os seguintes dados de um sistema:

id_cliente = "1025"
valor_contrato = "350000.80"
quantidade_parcelas = "24"

# Objetivo: converter os campos para os tipos adequados, calcular o valor de cada parcela e exibir o resultado com duas casas decimais.


print("Resposta exercício 02 - Conversão de dados \n")


id_cliente = int(id_cliente)
valor_contrato = float(valor_contrato)
quantidade_parcelas = int(quantidade_parcelas)

total = valor_contrato / quantidade_parcelas

print(f"Valor: R$ {total:.2f}")


print("-----------------------------------------------------------------------------")

# Exercício 03 — Probabilidade ajustada
# Vamos simular uma regra de negócio comercial:

oportunidade = "OS-2026-001"
valor_proposta = 500000
probabilidade = 75

# Objetivo: calcular o valor ponderado da oportunidade utilizando a probabilidade de fechamento.

print("Resposta exercício 03 — Probabilidade ajustada \n")

valor_ponderado = valor_proposta * (probabilidade / 100)

print(f"Oportunidade: {oportunidade}")
print(f"Valor ponderado: R$ {valor_ponderado:.2f}")