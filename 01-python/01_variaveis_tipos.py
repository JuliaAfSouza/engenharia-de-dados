# Conceito 1 — Variáveis

nome_cliente = "Empresa ABC"
id_cliente = 1001
valor_contrato = 150000.50
cliente_ativo = True
data_cancelamento = None

# Conceito 2 — Exibindo informações

# print() para exibir informações no terminal:
print(nome_cliente)
print(id_cliente)
print(valor_contrato)

# f-string para combinar textos e variáveis:
print(f"Cliente: {nome_cliente}")
print(f"Valor: R$ {valor_contrato:.2f}")

# Conceito 3 — Identificando tipos de dados

print(type(nome_cliente))
print(type(id_cliente))
print(type(valor_contrato))
print(type(cliente_ativo))
print(type(data_cancelamento))

# Conceito 4 — Conversão de tipos

id_cliente = "1001"
valor_contrato = "150000.50"

id_cliente = int(id_cliente)
valor_contrato = float(valor_contrato)

print(type(id_cliente))
print(type(valor_contrato))

#Conceito 5 — Operadores

valor_contrato = 150000
quantidade_parcelas = 12

valor_parcela = valor_contrato / quantidade_parcelas

print(valor_parcela)