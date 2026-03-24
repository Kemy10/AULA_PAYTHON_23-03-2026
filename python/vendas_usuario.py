#pedir para que o usuario digite o preço e qtd da coca e da pepsi

#Vendas

qtd_coca_cola = float(input("Quantas coca-cola você deseja: "))
qtd_pepsi = float (input("Quantas pepsi você deseja: "))


preco_coca = float(input("Qual o preço da coca-cola: "))
preco_pepsi = float(input("Qual o preço da Pepsi"))

investimento_total = 6000.00


linha = '-' * 63


print ("\n" + linha)
print (f'o total de vendas de latas de coca-cola foi de: R$ {qtd_coca_cola * preco_coca:,.2f}')
print (f'o total de vendas de latas de pepsi foi de: R$ {qtd_pepsi * preco_pepsi:,.2f}')

faturamento = (qtd_coca_cola * preco_coca) + (qtd_pepsi * preco_pepsi)

print (f'O faturamento das vendas de lata de refri foi de: R$ {faturamento}')

if investimento_total > faturamento:
    print("A empresa teve prejuízo nas vendas")
else:
    print("A empresa teve LUCRO nas vnedas")    

print (linha)    
