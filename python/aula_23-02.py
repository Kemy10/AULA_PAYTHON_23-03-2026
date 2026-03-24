#Vendas

qtd_coca_cola = 100
qtd_pepsi = 50


preco_coca = 4.50
preco_pepsi = 3.90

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
